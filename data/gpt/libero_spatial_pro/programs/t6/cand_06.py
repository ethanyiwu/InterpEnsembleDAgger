def program(robot):
    objects = robot.objects()
    boxes = [o for o in objects if o.category == "cookie_box"]
    bowls = [o for o in objects
             if o.category == "bowl" and "black" in o.description.lower()]

    def gap(a, b):
        return sum(max(0, abs(a.pos[i] - b.pos[i])
                       - (a.size[i] + b.size[i]) / 2) ** 2
                   for i in (0, 1))

    bowl = min(bowls, key=lambda b: min(gap(b, c) for c in boxes))
    plate = min((o for o in objects if o.category == "plate"),
                key=lambda p: gap(bowl, p))
    robot.grasp(bowl)
    robot.place_on(plate)
