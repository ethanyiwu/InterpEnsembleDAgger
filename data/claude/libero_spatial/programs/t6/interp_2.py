def program(robot):
    objs = robot.objects()
    box = next(o for o in objs if o.category == "cookie_box")
    plate = next(o for o in objs if o.category == "plate")
    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description]

    def gap(a, b):
        d = [max(0.0, abs(a.pos[i] - b.pos[i]) - (a.size[i] + b.size[i]) / 2) for i in range(3)]
        return math.sqrt(sum(x * x for x in d))

    bowl = min(bowls, key=lambda o: gap(o, box))
    robot.grasp(bowl)
    robot.place_on(plate)
