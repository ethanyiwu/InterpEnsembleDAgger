You are writing a Python program that controls a robot arm in a tabletop simulator.

## Task
Instruction: "stack the middle black bowl on the back black bowl"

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
  black bowl               category=bowl          pos=(-0.164, 0.032, 0.925) size=(0.107, 0.107, 0.051)
  black bowl               category=bowl          pos=(0.102, 0.145, 0.925) size=(0.107, 0.107, 0.051)
  black bowl               category=bowl          pos=(-0.046, 0.221, 0.925) size=(0.107, 0.107, 0.051)
  plate                    category=plate         pos=(-0.005, -0.0, 0.909) size=(0.137, 0.138, 0.019)
fixtures: cabinet
gripper at (-0.212, -0.008, 1.171)

## Output
Write a function `def program(robot):` that completes the task. Keep it short.
Output only the Python code in a single code block, no explanation.

## Existing program
Here is a program that already solves this task on the example scene:
```python
def program(robot):
    bowls = sorted([o for o in robot.objects() if o.category == "bowl" and "black" in o.description],
                   key=lambda o: o.pos[0])
    back = bowls[-1]
    middle = bowls[len(bowls) // 2]
    robot.grasp(middle)
    robot.place_on(back)
```
Write a *different* program for the same task. It must still complete the task correctly, but
identify the objects in a different way where that is reasonable.
