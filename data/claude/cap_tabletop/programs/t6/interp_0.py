def program(robot):
    objs = robot.objects()
    bowl = next(o for o in objs if o.category == "bowl" and "yellow" in o.description)
    for o in objs:
        if o.category == "block" and "blue" in o.description:
            robot.grasp(o)
            robot.place_on(bowl)
