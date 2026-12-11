def program(robot):
    objects = robot.objects()
    right, *middle, left = sorted(
        (obj for obj in objects if obj.category == "bowl"),
        key=lambda obj: obj.pos[1],
    )
    tray = next(obj for obj in objects if obj.category == "tray")

    def in_tray(bowl):
        return all(abs(bowl.pos[i] - tray.pos[i]) + bowl.size[i] / 2
                   <= tray.size[i] / 2 for i in (0, 1))

    robot.grasp(left)
    robot.place_on(right)
    if in_tray(right):
        return

    robot.grasp(right)
    robot.place_on(tray)

    bowls = [obj for obj in robot.objects() if obj.category == "bowl"]
    for bowl in middle:
        bowls.remove(min(bowls, key=lambda obj: math.dist(obj.pos, bowl.pos)))

    base, top = sorted(bowls, key=lambda obj: math.dist(obj.pos[:2], tray.pos[:2]))
    if in_tray(base) and not in_tray(top):
        robot.grasp(top)
        robot.place_on(base)
