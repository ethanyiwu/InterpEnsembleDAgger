"""The robot API that LLM-written programs see.

Programs only get categories, descriptions, positions and sizes. Internal
simulator names (e.g. ``akita_black_bowl_1``) stay hidden, so a program cannot
copy the right answer from a name.
"""
from dataclasses import dataclass, field

import numpy as np

from primitives import PrimitiveError, Robot  # noqa: F401  (re-exported for programs)

# simulator type -> (category, description)
CATALOG = {
    "akita_black_bowl": ("bowl", "black bowl"),
    "white_bowl": ("bowl", "white bowl"),
    "plate": ("plate", "plate"),
    "cream_cheese": ("cream_cheese", "cream cheese box"),
    "wine_bottle": ("wine_bottle", "wine bottle"),
    "alphabet_soup": ("can", "alphabet soup can"),
    "tomato_sauce": ("can", "tomato sauce can"),
    "salad_dressing": ("bottle", "salad dressing bottle"),
    "bbq_sauce": ("bottle", "bbq sauce bottle"),
    "ketchup": ("bottle", "ketchup bottle"),
    "milk": ("carton", "milk carton"),
    "orange_juice": ("carton", "orange juice carton"),
    "butter": ("box", "butter box"),
    "chocolate_pudding": ("box", "chocolate pudding box"),
    "basket": ("basket", "basket"),
    "cookies": ("cookie_box", "cookie box"),
    "cream_cheese_box": ("box", "cream cheese box"),
    "porcelain_mug": ("mug", "white mug"),
    "red_coffee_mug": ("mug", "red mug"),
    "white_yellow_mug": ("mug", "yellow and white mug"),
    "moka_pot": ("moka_pot", "moka pot"),
    "chefmate_8_frypan": ("pan", "frying pan"),
    "black_book": ("book", "black book"),
    "glazed_rim_porcelain_ramekin": ("ramekin", "ramekin"),
    "wooden_tray": ("tray", "wooden tray"),
    # LIBERO-PRO: recoloured or resized objects (``*_object`` suites) and distractors (``*_with_*``)
    "black_bowl": ("bowl", "black bowl"),
    "bigger_alphabet_soup": ("can", "alphabet soup can"),
    "yellow_tomato_sauce": ("can", "yellow tomato sauce can"),
    "green_butter": ("box", "green butter box"),
    "green_chocolate_pudding": ("box", "green chocolate pudding box"),
    "red_cream_cheese": ("cream_cheese", "red cream cheese box"),
    "red_basket": ("basket", "red basket"),
    "yellow_plate": ("plate", "yellow plate"),
    "libero_mug_yellow": ("mug", "yellow mug"),
    "red_box": ("box", "red box"),
    "red_sticker": ("stick", "red stick"),
    "blue_red_sticker": ("stick", "blue and red stick"),
    "yellow_book": ("book", "yellow book"),
}
FIXTURES = {
    "wooden_cabinet": ("cabinet", "wooden cabinet", "top_region"),
    "flat_stove": ("stove", "stove", "cook_region"),
    "wine_rack": ("wine_rack", "wine rack", None),
}


def _type_of(name):
    """akita_black_bowl_1 -> akita_black_bowl"""
    return name.rsplit("_", 1)[0]


@dataclass
class Obj:
    category: str
    description: str
    pos: tuple
    size: tuple
    _name: str = field(repr=False, default="")

    def __repr__(self):
        p = ", ".join(f"{v:.3f}" for v in self.pos)
        return f"Obj({self.description!r}, pos=({p}))"


class RobotAPI:
    """What a generated ``program(robot)`` receives."""

    def __init__(self, robot: Robot, seed=0, order=None):
        self._r = robot
        self._rng = np.random.default_rng(seed)
        self._order = order        # object names in scene-file order (so replay matches)
        self.trace = []   # (call, description, hidden name) for analysis

    def _make(self, name, table):
        t = _type_of(name)
        if t not in table:
            return None
        cat, desc = table[t][0], table[t][1]
        lo, hi = self._r.aabb(name)
        return Obj(cat, desc, tuple(np.round((lo + hi) / 2, 3)), tuple(np.round(hi - lo, 3)), name)

    def objects(self):
        names = self._order or self._r.object_names()
        objs = [o for o in (self._make(n, CATALOG) for n in names) if o]
        order = self._rng.permutation(len(objs))   # list order carries no information
        return [objs[i] for i in order]

    def fixtures(self):
        return [o for o in (self._make(n, FIXTURES) for n in self._r.fixture_names()) if o]

    def gripper_pos(self):
        return tuple(np.round(self._r.eef, 3))

    def grasp(self, obj):
        self.trace.append(("grasp", obj.description, obj._name))
        self._r.grasp(obj._name)

    def place_at(self, x, y):
        """Put the held object down on the table, centred at (x, y)."""
        self.trace.append(("place_at", f"{x:.3f},{y:.3f}", (float(x), float(y))))
        self._r.place_at_table((float(x), float(y)))

    def place_on(self, obj):
        self.trace.append(("place_on", obj.description, obj._name))
        t = _type_of(obj._name)
        if t in FIXTURES:
            site = FIXTURES[t][2]
            if site is None:
                raise PrimitiveError(f"cannot place on {obj.description}")
            self._r.place_on(f"{obj._name}_{site}")
        else:
            self._r.place_on(obj._name)


API_DOC = """\
- `robot.objects()` -> list of `Obj` (in arbitrary order). Each `Obj` has:
  - `.category`: str, e.g. "bowl", "plate", "cream_cheese", "wine_bottle"
  - `.description`: str, e.g. "black bowl"
  - `.pos`: (x, y, z) center position in meters (x forward, y left, z up)
  - `.size`: (dx, dy, dz) bounding-box size in meters
- `robot.fixtures()` -> list of `Obj` for furniture ("cabinet", "stove", "wine_rack").
- `robot.gripper_pos()` -> (x, y, z) of the gripper.
- `robot.grasp(obj)`: pick up `obj`. Raises `PrimitiveError` if the grasp fails.
- `robot.place_on(obj)`: put the held object on top of `obj` (or into it, for a basket).
- `robot.place_at(x, y)`: put the held object down on the table at position (x, y).
"""
