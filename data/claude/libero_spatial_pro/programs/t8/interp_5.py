def program(robot):
    objs = robot.objects()
    plate = next(o for o in objs if o.category == "plate")
    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description.lower()]
    if len(bowls) == 1:
        target = bowls[0]
    else:
        def d(o):
            return math.hypot(o.pos[0] - plate.pos[0], o.pos[1] - plate.pos[1])
        bowls.sort(key=d)
        target = bowls[0]
    robot.grasp(target)
    robot.place_on(plate)
