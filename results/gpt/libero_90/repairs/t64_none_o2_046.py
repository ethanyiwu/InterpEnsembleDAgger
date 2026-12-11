def program(robot):
    objects = robot.objects()
    bowls = sorted((obj for obj in objects if obj.category == "bowl"),
                   key=lambda obj: obj.pos[1])
    right_start = bowls[0].pos
    left = bowls[-1]
    tray = next(obj for obj in objects if obj.category == "tray")

    for use_center in (False, True, False):
        robot.grasp(left)
        if use_center:
            robot.place_at(*tray.pos[:2])
        else:
            robot.place_on(tray)

        objects = robot.objects()
        tray = next(obj for obj in objects if obj.category == "tray")
        bowls = [obj for obj in objects if obj.category == "bowl"]
        right = min(bowls, key=lambda obj: math.dist(obj.pos, right_start))
        left = min((obj for obj in bowls if obj is not right),
                   key=lambda obj: math.dist(obj.pos[:2], tray.pos[:2]))

        if all(abs(left.pos[i] - tray.pos[i]) <= tray.size[i] / 2
               for i in (0, 1)):
            robot.grasp(right)
            robot.place_on(left)
            return
