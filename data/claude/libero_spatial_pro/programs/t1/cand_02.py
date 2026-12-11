def program(robot):
    objs = robot.objects()
    ramekin = next(o for o in objs if o.category == "ramekin")
    plate = next(o for o in objs if o.category == "plate")
    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description]
    if not bowls:
        bowls = [o for o in objs if o.category == "bowl"]
    def dist(o):
        return math.hypot(o.pos[0] - ramekin.pos[0], o.pos[1] - ramekin.pos[1])
    bowl = min(bowls, key=dist)
    robot.grasp(bowl)
    robot.place_on(plate)
