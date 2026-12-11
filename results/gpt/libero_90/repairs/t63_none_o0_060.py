def program(robot):
    objects = robot.objects()
    bowls = sorted(
        (obj for obj in objects if obj.category == "bowl"),
        key=lambda obj: obj.pos[1],
    )
    right, left = bowls[0], bowls[-1]
    tray = next(obj for obj in objects if obj.category == "tray")
    original = sorted((right.pos, left.pos))

    robot.grasp(left)
    robot.place_on(right)
    robot.grasp(right)
    robot.place_on(tray)

    current = [obj for obj in robot.objects() if obj.category == "bowl"]
    for bowl in bowls[1:-1]:
        current.remove(min(current, key=lambda obj: math.dist(obj.pos, bowl.pos)))
    if sorted(obj.pos for obj in current) == original:
        return

    base, upper = sorted(current, key=lambda obj: math.dist(obj.pos[:2], tray.pos[:2]))
    if math.dist(base.pos[:2], upper.pos[:2]) > min(base.size[:2]) / 2:
        robot.grasp(upper)
        robot.place_on(base)
