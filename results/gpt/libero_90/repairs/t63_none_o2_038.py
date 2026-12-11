def program(robot):
    objects = robot.objects()
    bowls = sorted((obj for obj in objects if obj.category == "bowl"),
                   key=lambda obj: obj.pos[1])
    right, left = bowls[0], bowls[-1]
    tray = next(obj for obj in objects if obj.category == "tray")
    left_pos = left.pos

    def in_tray(bowl):
        return all(abs(bowl.pos[i] - tray.pos[i]) + bowl.size[i] / 2
                   <= tray.size[i] / 2 for i in (0, 1))

    def refresh_bowls():
        current = [obj for obj in robot.objects() if obj.category == "bowl"]
        for bowl in bowls[1:-1]:
            current.remove(min(current, key=lambda obj: math.dist(obj.pos, bowl.pos)))
        return sorted(current, key=lambda obj: math.dist(obj.pos, left_pos))

    if not in_tray(right):
        robot.grasp(right)
        robot.place_on(tray)
        left, right = refresh_bowls()
        if not in_tray(right):
            robot.grasp(right)
            robot.place_at(*tray.pos[:2])
            left, right = refresh_bowls()

    robot.grasp(left)
    robot.place_on(right)
