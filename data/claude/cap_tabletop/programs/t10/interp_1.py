def program(robot):
    objs = robot.objects()
    red = next(o for o in objs if o.category == "block" and "red" in o.description)
    bowls = [o for o in objs if o.category == "bowl"]

    def gap(a, b):
        dx = max(0.0, abs(a.pos[0] - b.pos[0]) - (a.size[0] + b.size[0]) / 2)
        dy = max(0.0, abs(a.pos[1] - b.pos[1]) - (a.size[1] + b.size[1]) / 2)
        return math.hypot(dx, dy)

    target = min(bowls, key=lambda b: gap(red, b))
    robot.grasp(red)
    robot.place_on(target)
