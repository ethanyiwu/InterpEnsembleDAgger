You are writing a Python program that controls a robot arm in a tabletop simulator.

## Task
Instruction: "put both the alphabet soup and the cream cheese box in the basket"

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
  tomato sauce can         category=can           pos=(0.106, -0.186, 0.475) size=(0.063, 0.062, 0.076)
  basket                   category=basket        pos=(-0.0, 0.268, 0.507) size=(0.157, 0.17, 0.141)
  ketchup bottle           category=bottle        pos=(-0.196, -0.156, 0.51) size=(0.037, 0.056, 0.146)
  alphabet soup can        category=can           pos=(0.042, -0.104, 0.475) size=(0.063, 0.062, 0.076)
  cream cheese box         category=cream_cheese  pos=(-0.14, 0.042, 0.446) size=(0.081, 0.043, 0.018)
fixtures: 
gripper at (-0.065, 0.011, 0.668)

## Output
Write a function `def program(robot):` that completes the task. Keep it short.
Output only the Python code in a single code block, no explanation.

## Interpretation to implement
Implement exactly this reading of the instruction, even if you would have chosen another one:
exact-description-match: Pick the single object whose description matches 'alphabet soup' (e.g. 'alphabet soup can') and the single object whose description matches 'cream cheese box', and place each inside the basket.
