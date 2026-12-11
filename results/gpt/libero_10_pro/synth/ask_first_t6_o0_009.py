import math

def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    mug = min(
        (o for o in objects if o.category == "mug" and "white" in o.description.lower()),
        key=lambda o: o.description.lower() != "white mug",
    )
    pudding = next(o for o in objects if "chocolate pudding" in o.description.lower())

    x = math.ceil(20 * plate.pos[0] - 0.5) / 20
    clearance = (max(plate.size[1], mug.size[1]) + pudding.size[1]) / 2
    y = round(plate.pos[1] + clearance + 0.01, 2)

    robot.grasp(mug)
    robot.place_on(plate)
    robot.grasp(pudding)
    robot.place_at(x, y)
