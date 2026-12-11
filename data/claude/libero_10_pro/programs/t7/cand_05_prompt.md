You are writing a Python program that controls a robot arm in a tabletop simulator.

## Task
Instruction: "put both the alphabet soup and the cream cheese box in the basket"

## Robot API (the only functions you may call)
- `robot.objects()` -> list of `Obj` (in arbitrary order). Each `Obj` has:
  - `.category`: str, e.g. "bowl", "plate", "mug", "basket", "can"
  - `.description`: str, e.g. "black bowl", "white mug", "alphabet soup can"
  - `.pos`: (x, y, z) center position in meters (x forward, y left, z up)
  - `.size`: (dx, dy, dz) bounding-box size in meters
- `robot.fixtures()` -> list of `Obj` for furniture ("cabinet", "stove").
- `robot.gripper_pos()` -> (x, y, z) of the gripper.
- `robot.grasp(obj)`: pick up `obj`. Raises `PrimitiveError` if the grasp fails.
- `robot.place_on(obj)`: put the held object on top of `obj` (or into it, for a basket).
- `robot.place_at(x, y)`: put the held object down on the table at position (x, y).
The `math` module is available. Use plain Python; do not import other modules.

## Example scene (one of the scenes you are validated on)
objects:
  tomato sauce can         category=can           pos=(0.106, -0.186, 0.475) size=(0.063, 0.062, 0.076)
  basket                   category=basket        pos=(-0.0, 0.268, 0.507) size=(0.157, 0.17, 0.141)
  ketchup bottle           category=bottle        pos=(-0.196, -0.156, 0.51) size=(0.037, 0.056, 0.146)
  alphabet soup can        category=can           pos=(0.042, -0.104, 0.475) size=(0.063, 0.062, 0.076)
  cream cheese box         category=cream_cheese  pos=(-0.14, 0.042, 0.446) size=(0.081, 0.043, 0.018)
fixtures: 
gripper at (-0.065, 0.011, 0.668)

## Output
Write a function `def program(robot):` that completes the task. Keep it short.
Output only the Python code in a single code block, no explanation.

## Existing program
Here is a program that already solves this task on the example scene:
```python
def program(robot):
    objs = robot.objects()

    def find(*keys, cat=None):
        for o in objs:
            d = o.description.lower()
            if (cat and o.category == cat) or any(k in d for k in keys):
                return o
        return None

    basket = find("basket", cat="basket")
    targets = [find("alphabet soup"), find("cream cheese", cat="cream_cheese")]

    for t in targets:
        if t is None:
            continue
        for _ in range(3):
            try:
                robot.grasp(t)
                break
            except PrimitiveError:
                continue
        else:
            continue
        robot.place_on(basket)
```
Write a *different* program for the same task. It must still complete the task correctly, but
identify the objects in a different way where that is reasonable.
