def program(robot):
    objs = robot.objects()
    block = next(o for o in objs if o.category == "block" and "red" in o.description)
    bowl = next(o for o in objs if o.category == "bowl" and "green" in o.description)
    for _ in range(3):
        try:
            robot.grasp(block)
            break
        except Exception:
            pass
    robot.place_on(bowl)
