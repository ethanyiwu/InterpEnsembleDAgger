You are writing a Python program that controls a robot arm in a tabletop simulator.

## Task
Instruction: "put the warm-colored blocks in the gray bowl"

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
  cyan block               category=block         pos=(0.367, -0.192, 0.021) size=(0.04, 0.04, 0.04)
  purple block             category=block         pos=(0.665, -0.172, 0.021) size=(0.04, 0.04, 0.04)
  blue bowl                category=bowl          pos=(0.676, 0.054, 0.02) size=(0.126, 0.123, 0.043)
  gray bowl                category=bowl          pos=(0.38, 0.166, 0.02) size=(0.126, 0.123, 0.043)
  green block              category=block         pos=(0.414, 0.02, 0.021) size=(0.04, 0.04, 0.04)
  yellow block             category=block         pos=(0.547, 0.185, 0.021) size=(0.04, 0.04, 0.04)
fixtures: 
gripper at (0.492, 0.134, 0.331)

## Output
Write a function `def program(robot):` that completes the task. Keep it short.
Output only the Python code in a single code block, no explanation.

## Existing program
Here is a program that already solves this task on the example scene:
```python
def program(robot):
    warm = ("red", "orange", "yellow", "pink", "magenta", "gold", "brown", "maroon", "crimson", "amber", "coral")
    objs = robot.objects()
    bowl = next(o for o in objs if o.category == "bowl" and "gray" in o.description.lower()
                or o.category == "bowl" and "grey" in o.description.lower())
    for o in objs:
        if o.category == "block" and any(c in o.description.lower().split() for c in warm):
            for _ in range(3):
                try:
                    robot.grasp(o)
                    robot.place_on(bowl)
                    break
                except PrimitiveError:
                    pass
```
Write a *different* program for the same task. It must still complete the task correctly, but
identify the objects in a different way where that is reasonable.
