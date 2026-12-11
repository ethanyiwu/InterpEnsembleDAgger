def program(robot):
    bowls = [o for o in robot.objects()
             if o.category == "bowl" and "black" in o.description.lower()]
    middle = min(bowls, key=lambda b: sum(
        math.hypot(b.pos[0] - o.pos[0], b.pos[1] - o.pos[1])
        for o in bowls))
    cabinet = next(o for o in robot.fixtures() if o.category == "cabinet")
    robot.grasp(middle)
    robot.place_on(cabinet)
