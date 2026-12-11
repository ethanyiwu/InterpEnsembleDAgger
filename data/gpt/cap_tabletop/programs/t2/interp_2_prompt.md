You are writing a Python program that controls a robot arm in a tabletop simulator.

## Task
Instruction: "put the cool-colored blocks in the brown bowl"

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
  brown bowl               category=bowl          pos=(0.458, -0.073, 0.02) size=(0.126, 0.123, 0.043)
  pink block               category=block         pos=(0.357, -0.177, 0.021) size=(0.04, 0.04, 0.04)
  gray block               category=block         pos=(0.605, 0.111, 0.021) size=(0.04, 0.04, 0.04)
  cyan block               category=block         pos=(0.314, 0.13, 0.021) size=(0.04, 0.04, 0.04)
  green bowl               category=bowl          pos=(0.635, -0.067, 0.02) size=(0.126, 0.123, 0.043)
  brown block              category=block         pos=(0.581, -0.186, 0.021) size=(0.04, 0.04, 0.04)
fixtures: 
gripper at (0.492, 0.134, 0.331)

## Output
Write a function `def program(robot):` that completes the task. Keep it short.
Output only the Python code in a single code block, no explanation.

## Interpretation to implement
Implement exactly this reading of the instruction, even if you would have chosen another one:
Cool undertones: Pick all blocks whose particular shades have cool undertones, including cool pinks and cool grays but excluding warm variants of otherwise cool color families, and place them wholly inside the brown bowl.
