def program(robot):
    bowls = [
        o for o in robot.objects()
        if o.category == "bowl" and "black" in o.description.lower()
    ]
    axis = max((1, 0), key=lambda i: max(o.pos[i] for o in bowls)
                                   - min(o.pos[i] for o in bowls))
    bowls.sort(key=lambda o: o.pos[axis])
    cabinet = next(o for o in robot.fixtures() if o.category == "cabinet")
    robot.grasp(bowls[len(bowls) // 2])
    robot.place_on(cabinet)
