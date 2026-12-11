def program(robot):
    objs = robot.objects()
    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description.lower()]
    plate = next(o for o in objs if o.category == "plate")

    def total_dist(b):
        return sum(math.hypot(b.pos[0] - o.pos[0], b.pos[1] - o.pos[1]) for o in bowls if o is not b)

    target = min(bowls, key=total_dist)
    robot.grasp(target)
    robot.place_on(plate)
