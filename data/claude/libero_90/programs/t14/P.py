def program(robot):
    bowls = [o for o in robot.objects() if o.category == "bowl" and "black" in o.description]
    plate = next(o for o in robot.objects() if o.category == "plate")

    def total_dist(b):
        return sum(math.hypot(b.pos[0] - o.pos[0], b.pos[1] - o.pos[1]) for o in bowls if o is not b)

    target = min(bowls, key=total_dist)

    for _ in range(3):
        try:
            robot.grasp(target)
            break
        except PrimitiveError:
            continue
    robot.place_on(plate)
