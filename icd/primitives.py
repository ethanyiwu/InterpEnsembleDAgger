"""Scripted manipulation primitives for LIBERO, built on simulator poses.

All motion uses the default OSC_POSE controller (delta pose, 20 Hz). The gripper
keeps a fixed top-down orientation; fingers close along the world y axis.
"""
import numpy as np

import geom

OPEN, CLOSE = -1.0, 1.0
POS_SCALE = 0.05   # OSC output_max for position (m per step at input 1.0)
ROT_SCALE = 0.5    # OSC output_max for rotation (rad per step at input 1.0)


class PrimitiveError(Exception):
    """A primitive could not complete (e.g. grasp missed). Raised loudly."""


def _axis_angle(R):
    """Axis-angle vector of a rotation matrix."""
    cos = np.clip((np.trace(R) - 1) / 2, -1.0, 1.0)
    ang = np.arccos(cos)
    if ang < 1e-6:
        return np.zeros(3)
    v = np.array([R[2, 1] - R[1, 2], R[0, 2] - R[2, 0], R[1, 0] - R[0, 1]])
    return v / (2 * np.sin(ang)) * ang


class Robot:
    """Wraps a LIBERO env and exposes pose queries and primitives."""

    def __init__(self, env, max_steps=600, record=False):
        self.env = env
        self.inner = env.env
        self.sim = self.inner.sim
        self.max_steps = max_steps
        self.steps = 0
        self.record = record
        self.frames = []
        self.log = []          # list of (primitive, args, result)
        self.held = None
        self.obs = self.inner._get_observations(force_update=True)
        sid = self.sim.model.site_name2id(self.inner.robots[0].gripper.important_sites["grip_site"])
        self._grip_site = sid
        self.R_down = self.sim.data.site_xmat[sid].reshape(3, 3).copy()
        self.gripper = OPEN

    # ------------------------------------------------------------------ state
    @property
    def eef(self):
        return self.sim.data.site_xpos[self._grip_site].copy()

    def object_names(self):
        return list(self.inner.objects_dict.keys())

    def fixture_names(self):
        return list(self.inner.fixtures_dict.keys())

    def _body(self, name):
        if name in self.inner.objects_dict:
            return self.inner.objects_dict[name].root_body
        if name in self.inner.fixtures_dict:
            return self.inner.fixtures_dict[name].root_body
        raise KeyError(name)

    def pose(self, name):
        """Center position of an object/fixture (bounding-box center)."""
        lo, hi = self.aabb(name)
        return (lo + hi) / 2

    def aabb(self, name):
        return geom.body_aabb(self.sim, self._body(name))

    def site(self, name):
        return self.sim.data.site_xpos[self.sim.model.site_name2id(name)].copy()

    def success(self):
        return bool(self.env.check_success())

    # ---------------------------------------------------------------- control
    def _step(self, action):
        if self.steps >= self.max_steps:
            raise PrimitiveError("step budget exhausted")
        obs, _, _, _ = self.env.step(action)
        self.obs = obs
        self.steps += 1
        if self.record and "agentview_image" in obs and self.steps % 2 == 0:
            self.frames.append(obs["agentview_image"][::-1].copy())

    def _rot_action(self):
        R = self.sim.data.site_xmat[self._grip_site].reshape(3, 3)
        err = _axis_angle(self.R_down @ R.T)
        return np.clip(err / ROT_SCALE * 2.0, -1, 1)

    def move_to(self, target, tol=0.006, max_steps=150, gain=8.0, max_speed=1.0):
        target = np.asarray(target, dtype=float)
        for _ in range(max_steps):
            err = target - self.eef
            if np.linalg.norm(err) < tol:
                return True
            a = np.zeros(7)
            a[:3] = np.clip(err / POS_SCALE * gain, -max_speed, max_speed)
            a[3:6] = self._rot_action()
            a[6] = self.gripper
            self._step(a)
        return np.linalg.norm(target - self.eef) < 3 * tol

    def actuate(self, g, n=15):
        self.gripper = g
        for _ in range(n):
            a = np.zeros(7)
            a[3:6] = self._rot_action()
            a[6] = g
            self._step(a)

    def wait(self, n=10):
        self.actuate(self.gripper, n)

    def finger_gap(self):
        q = self.obs["robot0_gripper_qpos"]
        return float(abs(q[0] - q[1]))

    # ------------------------------------------------------------- primitives
    def grasp_point(self, name):
        """Where to put the grip site to pick up an object, by shape."""
        lo, hi = self.aabb(name)
        c = (lo + hi) / 2
        size = hi - lo
        if size[0] > 0.075 and size[1] > 0.075:          # wide (bowl): pinch the rim
            return np.array([c[0], hi[1] - 0.012, hi[2] - 0.012])
        if size[2] > 0.10:                                # tall (bottle): grasp near the top,
            return np.array([c[0], c[1], hi[2] - 0.045])  # since the palm would hit the cap
        return np.array([c[0], c[1], max(hi[2] - 0.012, lo[2] + 0.008)])  # small box

    def grasp(self, name, clearance=0.10):
        """Pick up an object. Raises PrimitiveError if nothing is held."""
        g = self.grasp_point(name)
        self.actuate(OPEN, 8)
        self.move_to(self.eef + np.array([0, 0, max(0.0, g[2] + clearance - self.eef[2])]))
        self.move_to(g + np.array([0, 0, clearance]))
        self.move_to(g + np.array([0, 0, 0.02]), max_speed=0.6)
        self.move_to(g, tol=0.004, max_speed=0.3)
        self.actuate(CLOSE, 20)
        z0 = self.aabb(name)[0][2]
        self.move_to(self.eef + np.array([0, 0, clearance + 0.05]), max_speed=0.6)
        lifted = self.aabb(name)[0][2] - z0
        ok = lifted > 0.04 and self.finger_gap() > 0.002
        self.log.append(("grasp", name, ok))
        if not ok:
            raise PrimitiveError(f"grasp failed: {name} lifted {lifted:.3f} m")
        self.held = name
        return True

    def place_at(self, xy, surface_z, clearance=0.08):
        """Lower the held object so its bottom is just above surface_z at xy, then release."""
        if self.held is None:
            raise PrimitiveError("place called with empty gripper")
        lo, hi = self.aabb(self.held)
        obj_c = (lo + hi) / 2
        # offset between grip site and the object's bottom-center
        off = self.eef - np.array([obj_c[0], obj_c[1], lo[2]])
        top = max(self.eef[2], surface_z + off[2] + clearance)
        self.move_to(np.array([self.eef[0], self.eef[1], top]))
        above = np.array([xy[0] + off[0], xy[1] + off[1], top])
        self.move_to(above, tol=0.008)
        self.move_to(np.array([above[0], above[1], surface_z + off[2] + 0.025]), max_speed=0.5)
        self.move_to(np.array([above[0], above[1], surface_z + off[2] + 0.005]), max_speed=0.15)
        self.actuate(OPEN, 25)
        self.log.append(("place", self.held, tuple(np.round(xy, 3))))
        self.held = None
        self.move_to(self.eef + np.array([0, 0, 0.08]), max_speed=0.3)
        self.wait(10)

    def place_at_table(self, xy):
        """Release the held object on the table at xy (table height = lowest resting object)."""
        others = [n for n in self.object_names() if n != self.held]
        z = min(self.aabb(n)[0][2] for n in others) if others else self.aabb(self.held)[0][2] - 0.1
        self.place_at(np.asarray(xy), z)

    def place_on(self, target):
        """Place the held object on an object/fixture or a named region site."""
        if target in self.inner.objects_dict or target in self.inner.fixtures_dict:
            lo, hi = self.aabb(target)
            xy = (lo[:2] + hi[:2]) / 2
            z = hi[2]
        else:  # a region site, e.g. wine_rack_1_top_region
            p = self.site(target)
            xy, z = p[:2], p[2]
        self.place_at(xy, z)
