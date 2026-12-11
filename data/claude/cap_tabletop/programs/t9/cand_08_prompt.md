You are writing a Python program that controls a robot arm in a tabletop simulator.

## Task
Instruction: "put the forest-colored blocks in the pink bowl"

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
  red bowl                 category=bowl          pos=(0.533, -0.042, 0.02) size=(0.126, 0.123, 0.043)
  cyan block               category=block         pos=(0.4, 0.053, 0.021) size=(0.04, 0.04, 0.04)
  pink bowl                category=bowl          pos=(0.517, 0.17, 0.02) size=(0.126, 0.123, 0.043)
  green block              category=block         pos=(0.396, -0.121, 0.021) size=(0.04, 0.04, 0.04)
  gray block               category=block         pos=(0.665, -0.132, 0.021) size=(0.04, 0.04, 0.04)
  purple block             category=block         pos=(0.692, 0.109, 0.021) size=(0.04, 0.04, 0.04)
fixtures: 
gripper at (0.492, 0.134, 0.331)

## Output
Write a function `def program(robot):` that completes the task. Keep it short.
Output only the Python code in a single code block, no explanation.

## Existing program
Here is a program that already solves this task on the example scene:
```python
def program(robot):
    greens = ("green", "forest", "olive", "lime", "emerald", "moss", "jade")
    objs = robot.objects()
    bowl = next(o for o in objs if o.category == "bowl" and "pink" in o.description.lower())
    blocks = [o for o in objs if o.category == "block"
              and any(g in o.description.lower() for g in greens)]
    for b in blocks:
        for _ in range(3):
            try:
                robot.grasp(b)
                robot.place_on(bowl)
                break
            except Exception:
                pass
```
Write a *different* program for the same task. It must still complete the task correctly, but
identify the objects in a different way where that is reasonable.
