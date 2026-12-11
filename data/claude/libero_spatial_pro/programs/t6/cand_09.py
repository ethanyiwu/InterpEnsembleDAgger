def program(robot):
    objs = robot.objects()
    box = [o for o in objs if "box" in o.category or "box" in o.description][0]
    plate = [o for o in objs if "plate" in o.description][0]
    bowls = [o for o in objs if "bowl" in o.description and "black" in o.description]
    bowls.sort(key=lambda o: (o.pos[0] - box.pos[0]) ** 2 + (o.pos[1] - box.pos[1]) ** 2)
    robot.grasp(bowls[0])
    robot.place_on(plate)
