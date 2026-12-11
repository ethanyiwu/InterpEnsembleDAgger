def program(robot):
    objects = robot.objects()
    bowls = [o for o in objects if o.category == "bowl"]
    left, right = max(
        ((a, b) for a in bowls for b in bowls if a is not b),
        key=lambda p: p[0].pos[1] + p[0].size[1] / 2
                      - p[1].pos[1] + p[1].size[1] / 2
    )
    tray = next(o for o in objects if o.category == "tray")
    robot.grasp(left)
    robot.place_on(right)
    robot.grasp(right)
    robot.place_on(tray)
