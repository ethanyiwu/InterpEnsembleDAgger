def program(robot):
    bowls = [o for o in robot.objects() if o.category == "bowl" and "black" in o.description]
    def d(a, b):
        return math.hypot(a.pos[0] - b.pos[0], a.pos[1] - b.pos[1])
    middle = min(bowls, key=lambda o: sum(d(o, b) for b in bowls))
    others = [b for b in bowls if b is not middle]
    back = min(others, key=lambda o: o.pos[0])
    robot.grasp(middle)
    robot.place_on(back)
