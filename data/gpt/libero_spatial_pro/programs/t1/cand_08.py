def program(robot):
    objects = robot.objects()
    bowls = [o for o in objects
             if o.category == "bowl" and "black" in o.description.lower()]
    ramekins = [o for o in objects if o.category == "ramekin"]

    def gap(b, r):
        return sum(max(0, abs(b.pos[i] - r.pos[i])
                       - (b.size[i] + r.size[i]) / 2) ** 2
                   for i in (0, 1))

    target = min(bowls, key=lambda b: min(gap(b, r) for r in ramekins))
    plate = next(o for o in objects if o.category == "plate")
    robot.grasp(target)
    robot.place_on(plate)
