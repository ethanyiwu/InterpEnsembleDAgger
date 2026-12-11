You are writing a Python program that controls a robot arm in a tabletop simulator.

## Task
Instruction: "put the things that go in the fridge in the basket"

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
  cream cheese box         category=cream_cheese  pos=(0.052, -0.101, 0.009) size=(0.081, 0.043, 0.018)
  alphabet soup can        category=can           pos=(-0.119, -0.243, 0.038) size=(0.063, 0.063, 0.076)
  orange juice carton      category=carton        pos=(-0.2, -0.08, 0.066) size=(0.053, 0.053, 0.131)
  butter box               category=box           pos=(0.148, 0.026, 0.009) size=(0.076, 0.04, 0.017)
  basket                   category=basket        pos=(0.006, 0.257, 0.071) size=(0.157, 0.17, 0.141)
  milk carton              category=carton        pos=(-0.149, 0.057, 0.066) size=(0.053, 0.053, 0.131)
  tomato sauce can         category=can           pos=(0.1, -0.203, 0.038) size=(0.063, 0.062, 0.076)
fixtures: 
gripper at (-0.157, 0.002, 0.26)

## Output
Write a function `def program(robot):` that completes the task. Keep it short.
Output only the Python code in a single code block, no explanation.

## Existing program
Here is a program that already solves this task on the example scene:
```python
def program(robot):
    objects = robot.objects()
    basket = next(o for o in objects if o.category == "basket")
    fridge_items = ("milk", "cheese", "butter", "juice", "yogurt", "yoghurt", "eggs")
    for obj in objects:
        name = (obj.category + " " + obj.description).lower()
        if obj is basket or not any(item in name for item in fridge_items):
            continue
        for _ in range(3):
            try:
                robot.grasp(obj)
            except PrimitiveError:
                continue
            robot.place_on(basket)
            break
```
Write a *different* program for the same task. It must still complete the task correctly, but
identify the objects in a different way where that is reasonable.
