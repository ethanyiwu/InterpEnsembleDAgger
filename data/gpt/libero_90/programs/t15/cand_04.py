def program(robot):
    bowls = [o for o in robot.objects()
             if o.category == "bowl" and "black" in o.description.lower()]
    middle = min(bowls, key=lambda b: sum(
        (b.pos[0] - o.pos[0])**2 + (b.pos[1] - o.pos[1])**2
        for o in bowls))
    cabinet = next(f for f in robot.fixtures() if f.category == "cabinet")
    robot.grasp(middle)
    robot.place_on(cabinet)
