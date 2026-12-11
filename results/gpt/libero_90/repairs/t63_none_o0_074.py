def program(robot):
    objects = robot.objects()
    bowls = sorted(
        (obj for obj in objects if obj.category == "bowl"),
        key=lambda obj: obj.pos[1],
    )
    right, left = bowls[0], bowls[-1]
    tray = next(obj for obj in objects if obj.category == "tray")
    x, y, _ = tray.pos
    other_positions = {bowl.pos for bowl in bowls[1:-1]}
    initial_positions = {right.pos, left.pos}

    robot.grasp(left)
    robot.place_on(right)
    robot.grasp(right)
    robot.place_at(x, y)

    pair = [
        obj for obj in robot.objects()
        if obj.category == "bowl" and obj.pos not in other_positions
    ]
    if len(pair) != 2 or {obj.pos for obj in pair} == initial_positions:
        return

    def in_tray(obj):
        return (abs(obj.pos[0] - x) <= tray.size[0] / 2
                and abs(obj.pos[1] - y) <= tray.size[1] / 2)

    base, top = sorted(pair, key=lambda obj: (not in_tray(obj), obj.pos[2]))
    if in_tray(base) and (
        top.pos[2] <= base.pos[2]
        or abs(top.pos[0] - base.pos[0]) > base.size[0] / 4
        or abs(top.pos[1] - base.pos[1]) > base.size[1] / 4
    ):
        robot.grasp(top)
        robot.place_on(base)
