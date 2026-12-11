You are writing a Python program that controls a robot arm in a tabletop simulator.

## Task
Instruction: "stack the black bowl at the front on the black bowl in the middle"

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
  black bowl               category=bowl          pos=(-0.151, 0.066, 0.925) size=(0.107, 0.107, 0.051)
  black bowl               category=bowl          pos=(0.077, 0.145, 0.925) size=(0.107, 0.107, 0.051)
  black bowl               category=bowl          pos=(-0.043, 0.187, 0.925) size=(0.107, 0.107, 0.051)
  plate                    category=plate         pos=(0.0, 0.007, 0.909) size=(0.137, 0.138, 0.019)
fixtures: cabinet
gripper at (-0.218, -0.004, 1.161)

## Output
Write a function `def program(robot):` that completes the task. Keep it short.
Output only the Python code in a single code block, no explanation.

## Interpretation to implement
Implement exactly this reading of the instruction, even if you would have chosen another one:
Appearance-based nested stack: Among all vessels that appear black and bowl-shaped regardless of category label, pick the one with the smallest x coordinate and lower it upright into the distinct vessel nearest their median x coordinate until it forms a nested stack.
