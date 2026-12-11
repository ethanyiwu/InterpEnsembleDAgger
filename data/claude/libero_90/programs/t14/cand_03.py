def program(robot):
    bowls = [o for o in robot.objects() if o.category == "bowl" and "black" in o.description]
    plate = next(o for o in robot.objects() if o.category == "plate")

    def d(a, b):
        return math.hypot(a.pos[0] - b.pos[0], a.pos[1] - b.pos[1])

    middle = min(bowls, key=lambda b: sum(d(b, o) for o in bowls))
    for _ in range(3):
        try:
            robot.grasp(middle)
            break
        except PrimitiveError:
            pass
    robot.place_on(plate)
