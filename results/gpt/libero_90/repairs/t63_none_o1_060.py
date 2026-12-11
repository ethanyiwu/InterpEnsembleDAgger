def program(robot):
    import math

    objects = robot.objects()
    tray = next(obj for obj in objects if obj.category == "tray")
    bowls = sorted((obj for obj in objects if obj.category == "bowl"),
                   key=lambda obj: obj.pos[1])
    right, left = bowls[0], bowls[-1]
    left_start = left.pos

    def in_tray(bowl):
        return (
            all(abs(bowl.pos[i] - tray.pos[i]) + bowl.size[i] / 2
                <= tray.size[i] / 2 + 0.002 for i in (0, 1))
            and bowl.pos[2] - bowl.size[2] / 2
            >= tray.pos[2] - tray.size[2] / 2 - 0.002
        )

    def locate_bowls():
        current = [obj for obj in robot.objects() if obj.category == "bowl"]
        left = min(current, key=lambda obj: math.dist(obj.pos, left_start))
        right = min((obj for obj in current if obj is not left),
                    key=lambda obj: math.dist(obj.pos[:2], tray.pos[:2]))
        return right, left

    if not in_tray(right):
        robot.grasp(right)
        robot.place_on(tray)
        right, left = locate_bowls()
        if not in_tray(right):
            robot.grasp(right)
            robot.place_at(*tray.pos[:2])
            right, left = locate_bowls()

    robot.grasp(left)
    robot.place_on(right)
