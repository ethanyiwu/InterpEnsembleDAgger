def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    mug = next(o for o in objects
               if o.category == "mug" and "white" in o.description.lower())

    robot.grasp(mug)
    robot.place_on(plate)

    objects = robot.objects()
    plate_pos, mug_description = plate.pos, mug.description
    plate = min((o for o in objects if o.category == "plate"),
                key=lambda o: math.dist(o.pos, plate_pos))
    mug = min((o for o in objects
               if o.category == "mug" and o.description == mug_description),
              key=lambda o: math.dist(o.pos, plate.pos))
    pudding = next(o for o in objects
                   if "chocolate pudding" in o.description.lower())

    x, y, _ = plate.pos
    right_edge = min(y - plate.size[1] / 2, mug.pos[1] - mug.size[1] / 2)
    robot.grasp(pudding)
    robot.place_at(x, right_edge - pudding.size[1] / 2 - 0.01)
