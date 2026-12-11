You are writing a Python program that controls a robot arm in a tabletop simulator.

## Task
Instruction: "put the red mug on the left plate"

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
  yellow and white mug     category=mug           pos=(-0.038, 0.11, 0.488) size=(0.106, 0.14, 0.103)
  plate                    category=plate         pos=(0.02, 0.283, 0.446) size=(0.137, 0.138, 0.019)
  plate                    category=plate         pos=(-0.002, -0.301, 0.446) size=(0.137, 0.138, 0.019)
  white mug                category=mug           pos=(-0.098, -0.151, 0.49) size=(0.096, 0.125, 0.106)
  red mug                  category=mug           pos=(-0.218, -0.011, 0.503) size=(0.093, 0.123, 0.133)
fixtures: 
gripper at (-0.055, 0.001, 0.685)

## Output
Write a function `def program(robot):` that completes the task. Keep it short.
Output only the Python code in a single code block, no explanation.

## Existing program
Here is a program that already solves this task on the example scene:
```python
def program(robot):
    objs = robot.objects()
    mugs = [o for o in objs if o.category == "mug" and "red" in o.description.lower()]
    if not mugs:
        mugs = [o for o in objs if "red" in o.description.lower()]
    mug = mugs[0]
    plates = [o for o in objs if o.category == "plate"]
    left_plate = max(plates, key=lambda o: o.pos[1])
    for _ in range(3):
        try:
            robot.grasp(mug)
            break
        except PrimitiveError:
            mug = next(o for o in robot.objects() if o.description == mug.description)
    robot.place_on(left_plate)
```
Write a *different* program for the same task. It must still complete the task correctly, but
identify the objects in a different way where that is reasonable.
