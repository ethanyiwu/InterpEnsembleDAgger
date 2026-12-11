def program(robot):
    objs = robot.objects()
    plates = sorted([o for o in objs if o.category == "plate"], key=lambda o: o.pos[1])
    right_plate, left_plate = plates[0], plates[-1]
    white = next(o for o in objs if o.category == "mug" and o.description == "white mug")
    yw = next(o for o in objs if o.category == "mug" and o.description == "yellow and white mug")
    robot.grasp(white)
    robot.place_on(left_plate)
    robot.grasp(yw)
    robot.place_on(right_plate)
