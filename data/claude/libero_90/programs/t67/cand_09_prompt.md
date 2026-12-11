You are writing a Python program that controls a robot arm in a tabletop simulator.

## Task
Instruction: "put the white mug on the left plate"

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
  yellow and white mug     category=mug           pos=(-0.058, 0.086, 0.488) size=(0.106, 0.14, 0.103)
  plate                    category=plate         pos=(0.007, 0.279, 0.446) size=(0.137, 0.138, 0.019)
  plate                    category=plate         pos=(-0.003, -0.301, 0.446) size=(0.137, 0.138, 0.019)
  white mug                category=mug           pos=(-0.106, -0.145, 0.49) size=(0.096, 0.125, 0.106)
  red mug                  category=mug           pos=(-0.207, 0.018, 0.503) size=(0.093, 0.123, 0.133)
fixtures: 
gripper at (-0.055, 0.012, 0.683)

## Output
Write a function `def program(robot):` that completes the task. Keep it short.
Output only the Python code in a single code block, no explanation.

## Existing program
Here is a program that already solves this task on the example scene:
```python
def program(robot):
    objs = robot.objects()
    mugs = [o for o in objs if o.category == "mug"]
    exact = [o for o in mugs if o.description.strip().lower() == "white mug"]
    if exact:
        mug = exact[0]
    else:
        cands = [o for o in mugs if "white" in o.description.lower()] or mugs
        mug = min(cands, key=lambda o: len(o.description.split()))
    plates = [o for o in objs if o.category == "plate"]
    left_plate = max(plates, key=lambda o: o.pos[1])
    for _ in range(3):
        try:
            robot.grasp(mug)
            break
        except Exception:
            continue
    robot.place_on(left_plate)
```
Write a *different* program for the same task. It must still complete the task correctly, but
identify the objects in a different way where that is reasonable.
