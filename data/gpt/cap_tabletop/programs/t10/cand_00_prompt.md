You are writing a Python program that controls a robot arm in a tabletop simulator.

## Task
Instruction: "put the red block on the closest bowl"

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
  green block              category=block         pos=(0.434, -0.071, 0.021) size=(0.04, 0.04, 0.04)
  brown bowl               category=bowl          pos=(0.466, 0.161, 0.02) size=(0.126, 0.123, 0.043)
  blue block               category=block         pos=(0.618, 0.195, 0.021) size=(0.04, 0.04, 0.04)
  red block                category=block         pos=(0.35, 0.077, 0.021) size=(0.04, 0.04, 0.04)
  orange block             category=block         pos=(0.625, -0.08, 0.021) size=(0.04, 0.04, 0.04)
  gray bowl                category=bowl          pos=(0.521, -0.22, 0.02) size=(0.126, 0.123, 0.043)
fixtures: 
gripper at (0.492, 0.134, 0.331)

## Output
Write a function `def program(robot):` that completes the task. Keep it short.
Output only the Python code in a single code block, no explanation.
