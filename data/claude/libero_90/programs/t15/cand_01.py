def program(robot):
    bowls = [o for o in robot.objects() if o.category == "bowl" and "black" in o.description]

    def dist(a, b):
        return math.hypot(a.pos[0] - b.pos[0], a.pos[1] - b.pos[1])

    middle = min(bowls, key=lambda b: sum(dist(b, o) for o in bowls))
    cabinet = next(f for f in robot.fixtures() if "cabinet" in f.category or "cabinet" in f.description)
    robot.grasp(middle)
    robot.place_on(cabinet)
