def program(robot):
    objs = robot.objects()
    bowl = next(o for o in objs if o.category == "bowl" and o.description.split()[0] == "pink")
    for o in objs:
        if o.category == "block" and o.description.split()[0] == "green":
            robot.grasp(o)
            robot.place_on(bowl)
