def program(robot):
    objs = robot.objects()
    box = [o for o in objs if "cookie" in o.category or "cookie" in o.description][0]
    plate = [o for o in objs if "plate" in o.category][0]
    bowls = [o for o in objs if "bowl" in o.description and "black" in o.description]
    bx, by, _ = box.pos
    bowl = sorted(bowls, key=lambda o: (o.pos[0] - bx) ** 2 + (o.pos[1] - by) ** 2)[0]
    robot.grasp(bowl)
    robot.place_on(plate)
