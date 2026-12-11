You are writing a Python program that controls a robot arm in a tabletop simulator.

## Task
Instruction: "put the middle black bowl on top of the cabinet"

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
  black bowl               category=bowl          pos=(-0.138, 0.041, 0.925) size=(0.107, 0.107, 0.051)
  black bowl               category=bowl          pos=(0.092, 0.154, 0.925) size=(0.107, 0.107, 0.051)
  black bowl               category=bowl          pos=(-0.059, 0.218, 0.925) size=(0.107, 0.107, 0.051)
  plate                    category=plate         pos=(0.022, -0.021, 0.909) size=(0.137, 0.138, 0.019)
fixtures: cabinet
gripper at (-0.205, 0.011, 1.188)

## Output
Write a function `def program(robot):` that completes the task. Keep it short.
Output only the Python code in a single code block, no explanation.

## Existing program
Here is a program that already solves this task on the example scene:
```python
def program(robot):
    bowls = [o for o in robot.objects() if o.category == "bowl" and "black" in o.description.lower()]
    if not bowls:
        bowls = [o for o in robot.objects() if o.category == "bowl"]
    if len(bowls) <= 2:
        target = bowls[0]
    else:
        # Find the farthest-apart pair; the middle bowl lies between them.
        best, a, b = -1, bowls[0], bowls[1]
        for i in range(len(bowls)):
            for j in range(i + 1, len(bowls)):
                d = math.dist(bowls[i].pos[:2], bowls[j].pos[:2])
                if d > best:
                    best, a, b = d, bowls[i], bowls[j]
        ax, ay = b.pos[0] - a.pos[0], b.pos[1] - a.pos[1]
        proj = lambda o: (o.pos[0] - a.pos[0]) * ax + (o.pos[1] - a.pos[1]) * ay
        ordered = sorted(bowls, key=proj)
        target = ordered[len(ordered) // 2]
    cabinet = next(f for f in robot.fixtures() if "cabinet" in (f.category + f.description).lower())
    robot.grasp(target)
    robot.place_on(cabinet)
```
Write a *different* program for the same task. It must still complete the task correctly, but
identify the objects in a different way where that is reasonable.
