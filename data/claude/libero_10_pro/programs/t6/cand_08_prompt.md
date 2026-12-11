You are writing a Python program that controls a robot arm in a tabletop simulator.

## Task
Instruction: "put the white mug on the plate and put the chocolate pudding to the right of the plate"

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
  plate                    category=plate         pos=(0.149, 0.007, 0.446) size=(0.137, 0.138, 0.019)
  white mug                category=mug           pos=(-0.095, -0.134, 0.49) size=(0.096, 0.125, 0.106)
  red mug                  category=mug           pos=(-0.221, 0.02, 0.503) size=(0.093, 0.123, 0.133)
  chocolate pudding box    category=box           pos=(-0.039, 0.117, 0.45) size=(0.08, 0.046, 0.027)
fixtures: 
gripper at (-0.054, -0.008, 0.696)

## Output
Write a function `def program(robot):` that completes the task. Keep it short.
Output only the Python code in a single code block, no explanation.

## Existing program
Here is a program that already solves this task on the example scene:
```python
def program(robot):
    objs = robot.objects()
    plate = next(o for o in objs if o.category == "plate")
    mug = next(o for o in objs if o.category == "mug" and "white" in o.description.lower())
    pudding = next(o for o in objs if "pudding" in o.description.lower())

    def pick(o):
        for _ in range(3):
            try:
                robot.grasp(o)
                return
            except PrimitiveError:
                pass
        robot.grasp(o)

    pick(mug)
    robot.place_on(plate)

    pick(pudding)
    offset = plate.size[1] / 2 + max(pudding.size[0], pudding.size[1]) / 2 + 0.05
    robot.place_at(plate.pos[0], plate.pos[1] - offset)
```
Write a *different* program for the same task. It must still complete the task correctly, but
identify the objects in a different way where that is reasonable.
