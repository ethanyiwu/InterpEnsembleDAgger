def program(robot):
    objects = robot.objects()
    bowls = sorted(
        (obj for obj in objects if obj.category == "bowl"),
        key=lambda obj: obj.pos[1],
    )
    right, left = bowls[0], bowls[-1]
    tray = next(obj for obj in objects if obj.category == "tray")
    x, y, _ = tray.pos
    other_positions = {bowl.pos for bowl in bowls[1:]}

    def find_right():
        return min(
            (obj for obj in robot.objects() if obj.category == "bowl"),
            key=lambda obj: (
                obj.pos in other_positions,
                (obj.pos[0] - x) ** 2 + (obj.pos[1] - y) ** 2,
            ),
        )

    robot.grasp(right)
    robot.place_on(tray)
    right = find_right()
    if (abs(right.pos[0] - x) > tray.size[0] / 2
            or abs(right.pos[1] - y) > tray.size[1] / 2):
        robot.grasp(right)
        robot.place_at(x, y)
        right = find_right()

    robot.grasp(left)
    robot.place_on(right)
