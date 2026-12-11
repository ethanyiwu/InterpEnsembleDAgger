def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    mug = next(o for o in objects
               if o.category == "mug" and "white" in o.description.lower())
    plate_pos, mug_name = tuple(plate.pos), mug.description

    robot.grasp(mug)
    robot.place_on(plate)

    objects = robot.objects()
    plate = min((o for o in objects if o.category == "plate"),
                key=lambda o: math.dist(o.pos, plate_pos))
    mug = min((o for o in objects
               if o.category == "mug" and o.description == mug_name),
              key=lambda o: math.dist(o.pos, plate.pos))
    pudding = next(o for o in objects
                   if "chocolate pudding" in o.description.lower())

    x = plate.pos[0]
    right_edge = min(o.pos[1] - o.size[1] / 2 for o in (plate, mug))
    y = right_edge - pudding.size[1] / 2 - 0.01
    name = pudding.description
    robot.grasp(pudding)
    robot.place_at(x, y)

    pudding = min((o for o in robot.objects() if o.description == name),
                  key=lambda o: math.hypot(o.pos[0] - x, o.pos[1] - y))
    overlap = pudding.pos[1] + pudding.size[1] / 2 - right_edge
    if overlap > 0:
        robot.grasp(pudding)
        robot.place_at(x, y - overlap - 0.01)
