You are writing a Python program that controls a robot arm in a tabletop simulator.

## Task
Instruction: "put the canned food in the basket"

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
  alphabet soup can        category=can           pos=(-0.119, -0.243, 0.038) size=(0.063, 0.063, 0.076)
  butter box               category=box           pos=(-0.204, -0.082, 0.009) size=(0.076, 0.04, 0.017)
  milk carton              category=carton        pos=(0.105, -0.2, 0.066) size=(0.053, 0.053, 0.131)
  salad dressing bottle    category=bottle        pos=(0.05, -0.101, 0.073) size=(0.036, 0.053, 0.146)
  tomato sauce can         category=can           pos=(0.15, 0.027, 0.038) size=(0.063, 0.062, 0.076)
  cream cheese box         category=cream_cheese  pos=(-0.145, 0.063, 0.009) size=(0.081, 0.043, 0.018)
  basket                   category=basket        pos=(-0.003, 0.276, 0.071) size=(0.157, 0.17, 0.141)
fixtures: 
gripper at (-0.146, 0.001, 0.263)

## Output
Write a function `def program(robot):` that completes the task. Keep it short.
Output only the Python code in a single code block, no explanation.

## Existing program
Here is a program that already solves this task on the example scene:
```python
def program(robot):
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    cans = [o for o in objs if o.category == "can" or "can" in o.description.split()]
    for can in cans:
        for _ in range(3):
            try:
                robot.grasp(can)
                break
            except PrimitiveError:
                continue
        else:
            continue
        robot.place_on(basket)
```
Write a *different* program for the same task. It must still complete the task correctly, but
identify the objects in a different way where that is reasonable.
