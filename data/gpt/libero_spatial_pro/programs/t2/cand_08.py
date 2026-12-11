def program(robot):
    objects = robot.objects()
    bowls = [o for o in objects
             if {"black", "bowl"} <= set(o.description.lower().split())]
    bowls.sort(key=lambda o: math.hypot(o.pos[0], o.pos[1]))
    plates = [o for o in objects if o.category == "plate"]
    robot.grasp(bowls[0])
    robot.place_on(plates[0])
