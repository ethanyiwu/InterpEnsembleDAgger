You are writing a Python program that controls a robot arm in a tabletop simulator.

## Task
Instruction: "pick up the black bowl between the plate and the ramekin and place it on the plate"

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
  cookie box               category=cookie_box    pos=(0.058, 0.026, 0.909) size=(0.083, 0.062, 0.019)
  plate                    category=plate         pos=(0.053, 0.206, 0.909) size=(0.137, 0.138, 0.019)
  ramekin                  category=ramekin       pos=(-0.198, 0.189, 0.921) size=(0.089, 0.089, 0.042)
  black bowl               category=bowl          pos=(-0.063, 0.202, 0.925) size=(0.107, 0.107, 0.051)
  black bowl               category=bowl          pos=(-0.188, 0.32, 0.925) size=(0.107, 0.107, 0.051)
fixtures: cabinet, stove
gripper at (-0.211, -0.011, 1.174)

## Output
Write a function `def program(robot):` that completes the task. Keep it short.
Output only the Python code in a single code block, no explanation.

## Interpretation to implement
Implement exactly this reading of the instruction, even if you would have chosen another one:
Bowl-shaped vessel: Treat any black bowl-shaped vessel, including one categorized as a ramekin, as a bowl candidate, exclude the reference objects themselves, select the candidate whose tabletop center projects between the references and is nearest their midpoint, and place it centered on the plate.
