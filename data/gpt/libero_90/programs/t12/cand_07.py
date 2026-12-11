def program(robot):
    objects = robot.objects()
    bowls = [o for o in objects if o.description.lower() == "black bowl"]
    bowls.sort(key=lambda o: o.pos[0], reverse=True)
    plate = next(o for o in objects if o.category == "plate")
    robot.grasp(bowls[0])
    robot.place_on(plate)
