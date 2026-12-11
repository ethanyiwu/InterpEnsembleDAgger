def program(robot):
    objects = robot.objects()
    ramekins = [o for o in objects if o.category == "ramekin"]
    bowls = [o for o in objects
             if o.category == "bowl" and "black" in o.description.lower()]
    def distance(a, b):
        return sum((a.pos[i] - b.pos[i]) ** 2 for i in (0, 1))
    bowl = min(bowls, key=lambda b: min(distance(b, r) for r in ramekins))
    plate = min((o for o in objects if o.category == "plate"),
                key=lambda p: distance(bowl, p))
    robot.grasp(bowl)
    robot.place_on(plate)
