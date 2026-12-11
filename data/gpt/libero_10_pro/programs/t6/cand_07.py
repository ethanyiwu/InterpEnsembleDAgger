def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if "plate" in o.description.lower().split())
    mug = next(o for o in objects
               if {"white", "mug"} <= set(o.description.lower().split()))
    pudding = next(o for o in objects
                   if {"chocolate", "pudding"} <= set(o.description.lower().split()))

    robot.grasp(mug)
    robot.place_on(plate)
    robot.grasp(pudding)
    robot.place_at(plate.pos[0],
                   plate.pos[1] - (plate.size[1] + pudding.size[1]) / 2 - 0.03)
