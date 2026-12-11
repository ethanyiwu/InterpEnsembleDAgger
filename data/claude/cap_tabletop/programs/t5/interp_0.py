def program(robot):
    objs = robot.objects()
    bowl = next(o for o in objs if o.category == "bowl" and "blue" in o.description.lower())
    for o in objs:
        if o.category == "block" and o.description.lower().split()[0] == "yellow":
            try:
                robot.grasp(o)
                robot.place_on(bowl)
            except Exception:
                pass
