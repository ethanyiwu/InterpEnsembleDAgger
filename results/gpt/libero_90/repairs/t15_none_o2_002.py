def program(robot):
    bowls = [
        o for o in robot.objects()
        if o.category == "bowl" and "black" in o.description.lower()
    ]
    depth, width = (
        max(o.pos[i] for o in bowls) - min(o.pos[i] for o in bowls)
        for i in (0, 1)
    )
    axis = 0 if depth > width / 2 else 1
    bowls.sort(key=lambda o: o.pos[axis])
    cabinet = next(o for o in robot.fixtures() if o.category == "cabinet")
    robot.grasp(bowls[len(bowls) // 2])
    robot.place_on(cabinet)
