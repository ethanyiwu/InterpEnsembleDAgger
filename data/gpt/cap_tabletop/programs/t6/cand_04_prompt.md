You are writing a Python program that controls a robot arm in a tabletop simulator.

## Task
Instruction: "put the ocean-colored blocks in the yellow bowl"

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
  yellow block             category=block         pos=(0.346, 0.132, 0.021) size=(0.04, 0.04, 0.04)
  pink bowl                category=bowl          pos=(0.537, -0.213, 0.02) size=(0.126, 0.123, 0.043)
  brown block              category=block         pos=(0.361, -0.161, 0.021) size=(0.04, 0.04, 0.04)
  yellow bowl              category=bowl          pos=(0.679, 0.14, 0.02) size=(0.126, 0.123, 0.043)
  blue block               category=block         pos=(0.554, 0.001, 0.021) size=(0.04, 0.04, 0.04)
  green block              category=block         pos=(0.693, -0.061, 0.021) size=(0.04, 0.04, 0.04)
fixtures: 
gripper at (0.492, 0.134, 0.331)

## Output
Write a function `def program(robot):` that completes the task. Keep it short.
Output only the Python code in a single code block, no explanation.
