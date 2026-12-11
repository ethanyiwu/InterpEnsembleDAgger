You are writing a Python program that controls a robot arm in a tabletop simulator.

## Task
Instruction: "stack the left bowl on the right bowl and place them in the tray"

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
  chocolate pudding box    category=box           pos=(0.082, -0.218, 0.45) size=(0.08, 0.046, 0.027)
  black bowl               category=bowl          pos=(-0.111, -0.157, 0.462) size=(0.107, 0.107, 0.051)
  black bowl               category=bowl          pos=(-0.112, 0.041, 0.462) size=(0.107, 0.107, 0.051)
  wooden tray              category=tray          pos=(-0.016, 0.263, 0.478) size=(0.297, 0.167, 0.082)
fixtures: 
gripper at (-0.061, -0.001, 0.672)

## Output
Write a function `def program(robot):` that completes the task. Keep it short.
Output only the Python code in a single code block, no explanation.

## Interpretation to implement
Implement exactly this reading of the instruction, even if you would have chosen another one:
Nearest fully contained placement: Select the greatest-y and smallest-y centers among objects categorized as bowls, stack the left bowl atop the right bowl, and place the stack fully inside the tray at the feasible position requiring the least horizontal movement from the right bowl’s original center.
