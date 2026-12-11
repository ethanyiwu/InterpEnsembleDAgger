def program(robot):
    objs = robot.objects()
    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description.lower()]
    if not bowls:
        bowls = [o for o in objs if o.category == "bowl"]
    plate = next(o for o in objs if o.category == "plate")

    def d(a, b):
        return math.hypot(a.pos[0] - b.pos[0], a.pos[1] - b.pos[1])

    middle = min(bowls, key=lambda b: sum(d(b, o) for o in bowls))
    robot.grasp(middle)
    robot.place_on(plate)
