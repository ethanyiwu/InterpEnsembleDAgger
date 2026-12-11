"""Geometry helpers that read true object extents from MuJoCo."""
import numpy as np


def _subtree_bodies(model, root_id):
    ids = [root_id]
    for b in range(model.nbody):
        p = b
        while p != 0 and p != root_id:
            p = model.body_parentid[p]
        if p == root_id and b != root_id:
            ids.append(b)
    return ids


def body_aabb(sim, body_name, collision_only=True):
    """World-frame axis-aligned bounding box (lo, hi) of all geoms under a body."""
    m, d = sim.model, sim.data
    root = m.body_name2id(body_name)
    bodies = set(_subtree_bodies(m, root))
    pts = []
    for g in range(m.ngeom):
        if m.geom_bodyid[g] not in bodies:
            continue
        if collision_only and m.geom_contype[g] == 0 and m.geom_conaffinity[g] == 0:
            continue
        R = d.geom_xmat[g].reshape(3, 3)
        c = d.geom_xpos[g]
        if m.geom_type[g] == 7:  # mesh
            mid = m.geom_dataid[g]
            s, n = m.mesh_vertadr[mid], m.mesh_vertnum[mid]
            v = m.mesh_vert[s:s + n]
            pts.append(v @ R.T + c)
        else:
            size = m.geom_size[g]
            if m.geom_type[g] == 6:  # box
                h = size
            elif m.geom_type[g] in (2,):  # sphere
                h = np.array([size[0]] * 3)
            elif m.geom_type[g] in (3, 5):  # capsule, cylinder
                h = np.array([size[0], size[0], size[1] + (size[0] if m.geom_type[g] == 3 else 0)])
            else:
                h = np.array([m.geom_rbound[g]] * 3)
            corners = np.array([[sx, sy, sz] for sx in (-1, 1) for sy in (-1, 1) for sz in (-1, 1)]) * h
            pts.append(corners @ R.T + c)
    pts = np.concatenate(pts)
    return pts.min(0), pts.max(0)
