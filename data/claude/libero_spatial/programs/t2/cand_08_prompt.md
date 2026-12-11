You are writing a Python program that controls a robot arm in a tabletop simulator.

## Task
Instruction: "pick up the black bowl from table center and place it on the plate"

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
  cookie box               category=cookie_box    pos=(0.077, 0.038, 0.909) size=(0.083, 0.062, 0.019)
  plate                    category=plate         pos=(0.071, 0.201, 0.909) size=(0.137, 0.138, 0.019)
  ramekin                  category=ramekin       pos=(-0.202, 0.187, 0.921) size=(0.089, 0.089, 0.042)
  black bowl               category=bowl          pos=(-0.075, 0.015, 0.925) size=(0.107, 0.107, 0.051)
  black bowl               category=bowl          pos=(-0.002, 0.307, 0.925) size=(0.107, 0.107, 0.051)
fixtures: cabinet, stove
gripper at (-0.209, -0.004, 1.185)

## Output
Write a function `def program(robot):` that completes the task. Keep it short.
Output only the Python code in a single code block, no explanation.

## Existing program
Here is a program that already solves this task on the example scene:
```python
def program(robot):
    objs = robot.objects()
    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description.lower()] or \
            [o for o in objs if o.category == "bowl"]
    bowl = min(bowls, key=lambda o: math.hypot(o.pos[0], o.pos[1]))
    plate = next(o for o in objs if o.category == "plate")
    for _ in range(3):
        try:
            robot.grasp(bowl)
            break
        except PrimitiveError:
            pass
    robot.place_on(plate)
```
Write a *different* program for the same task. It must still complete the task correctly, but
identify the objects in a different way where that is reasonable.
