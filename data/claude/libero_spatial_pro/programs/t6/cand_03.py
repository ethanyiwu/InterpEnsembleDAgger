def program(robot):
    objs = robot.objects()
    box = next(o for o in objs if o.category == "cookie_box")
    plate = next(o for o in objs if o.category == "plate")
    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description]
    if not bowls:
        bowls = [o for o in objs if o.category == "bowl"]
    d = lambda o: math.hypot(o.pos[0] - box.pos[0], o.pos[1] - box.pos[1])
    bowl = min(bowls, key=d)
    try:
        robot.grasp(bowl)
    except Exception:
        robot.grasp(bowl)
    robot.place_on(plate)
