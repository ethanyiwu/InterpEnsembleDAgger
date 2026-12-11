You are writing a Python program that controls a robot arm in a tabletop simulator.

## Task
Instruction: "put the breakfast items in the basket"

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
  bbq sauce bottle         category=bottle        pos=(-0.143, 0.064, 0.054) size=(0.029, 0.047, 0.107)
  alphabet soup can        category=can           pos=(-0.199, -0.083, 0.038) size=(0.063, 0.063, 0.076)
  basket                   category=basket        pos=(0.012, 0.252, 0.071) size=(0.157, 0.17, 0.141)
  orange juice carton      category=carton        pos=(0.05, -0.1, 0.066) size=(0.053, 0.053, 0.131)
  salad dressing bottle    category=bottle        pos=(0.15, 0.029, 0.073) size=(0.036, 0.053, 0.146)
  chocolate pudding box    category=box           pos=(-0.12, -0.24, 0.014) size=(0.08, 0.046, 0.027)
  ketchup bottle           category=bottle        pos=(0.101, -0.2, 0.073) size=(0.037, 0.056, 0.146)
fixtures: 
gripper at (-0.158, -0.01, 0.256)

## Output
Write a function `def program(robot):` that completes the task. Keep it short.
Output only the Python code in a single code block, no explanation.

## Existing program
Here is a program that already solves this task on the example scene:
```python
def program(robot):
    objects = robot.objects()
    basket = next(o for o in objects if o.category == "basket")
    breakfast = (
        "cereal", "milk", "orange juice", "apple juice", "coffee", "tea",
        "bread", "toast", "oatmeal", "oats", "pancake", "pancakes",
        "waffle", "waffles", "egg", "eggs", "bacon", "yogurt",
        "bagel", "bagels", "croissant", "butter", "jam", "marmalade",
        "breakfast", "granola"
    )
    for obj in objects:
        description = " " + obj.description.lower().replace("-", " ") + " "
        if obj is not basket and any(" " + word + " " in description
                                     for word in breakfast):
            robot.grasp(obj)
            robot.place_on(basket)
```
Write a *different* program for the same task. It must still complete the task correctly, but
identify the objects in a different way where that is reasonable.
