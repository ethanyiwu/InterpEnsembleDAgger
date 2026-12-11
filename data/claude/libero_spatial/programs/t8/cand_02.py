def program(robot):
    objs = robot.objects()
    plate = next(o for o in objs if o.category == "plate")
    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description.lower()]
    if not bowls:
        bowls = [o for o in objs if o.category == "bowl"]

    def dist(o):
        return math.hypot(o.pos[0] - plate.pos[0], o.pos[1] - plate.pos[1])

    bowl = min(bowls, key=dist)
    for attempt in range(3):
        try:
            robot.grasp(bowl)
            break
        except PrimitiveError:
            if attempt == 2:
                raise
    robot.place_on(plate)
