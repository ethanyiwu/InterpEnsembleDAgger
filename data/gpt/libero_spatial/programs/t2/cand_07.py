def program(robot):
    objects = robot.objects()
    bowls = [o for o in objects
             if o.category == "bowl" and "black" in o.description.lower()]
    bowls.sort(key=lambda o: math.hypot(o.pos[0], o.pos[1]))
    plates = [o for o in objects if o.category == "plate"]
    plate = max(plates, key=lambda o: o.size[0] * o.size[1])
    robot.grasp(bowls[0])
    robot.place_on(plate)
