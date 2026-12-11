def program(robot):
    objects = robot.objects()
    bowls = [o for o in objects
             if o.category == "bowl" and "black" in o.description.lower()]
    bowls.sort(key=lambda o: abs(o.pos[0]) + abs(o.pos[1]))
    plates = [o for o in objects if o.category == "plate"]
    robot.grasp(bowls[0])
    robot.place_on(plates[0])
