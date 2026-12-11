You are writing a Python program that controls a robot arm in a tabletop simulator.

## Task
Instruction: "put the middle black bowl on the plate"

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
  black bowl               category=bowl          pos=(-0.155, 0.029, 0.925) size=(0.107, 0.107, 0.051)
  black bowl               category=bowl          pos=(0.116, 0.138, 0.925) size=(0.107, 0.107, 0.051)
  black bowl               category=bowl          pos=(-0.053, 0.225, 0.925) size=(0.107, 0.107, 0.051)
  plate                    category=plate         pos=(0.01, 0.023, 0.909) size=(0.137, 0.138, 0.019)
fixtures: cabinet
gripper at (-0.208, 0.003, 1.174)

## Output
Write a function `def program(robot):` that completes the task. Keep it short.
Output only the Python code in a single code block, no explanation.

## Existing program
Here is a program that already solves this task on the example scene:
```python
def program(robot):
    bowls = [o for o in robot.objects() if o.category == "bowl" and "black" in o.description]
    plate = next(o for o in robot.objects() if o.category == "plate")

    def total_dist(b):
        return sum(math.hypot(b.pos[0] - o.pos[0], b.pos[1] - o.pos[1]) for o in bowls if o is not b)

    target = min(bowls, key=total_dist)

    for _ in range(3):
        try:
            robot.grasp(target)
            break
        except PrimitiveError:
            continue
    robot.place_on(plate)
```
Write a *different* program for the same task. It must still complete the task correctly, but
identify the objects in a different way where that is reasonable.
