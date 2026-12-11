def program(robot):
    objs = robot.objects()
    box = next(o for o in objs if "cookie" in o.description or "cookie" in o.category)
    plate = next(o for o in objs if o.category == "plate")
    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description]
    d = lambda o: math.hypot(o.pos[0] - box.pos[0], o.pos[1] - box.pos[1])
    bowl = min(bowls, key=d)
    for _ in range(3):
        try:
            robot.grasp(bowl)
            break
        except Exception:
            pass
    robot.place_on(plate)
