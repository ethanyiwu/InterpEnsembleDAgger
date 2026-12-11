def program(robot):
    objects = robot.objects()
    bowl = max(
        (o for o in objects if o.category == "bowl" and "black" in o.description.lower()),
        key=lambda o: o.pos[1],
    )
    tray = next(o for o in objects if o.category == "tray")
    x, y, z = tray.pos

    robot.grasp(bowl)
    robot.place_on(tray)

    placed = min(
        (o for o in robot.objects() if o.category == "bowl" and o.description == bowl.description),
        key=lambda o: (o.pos[0] - x) ** 2 + (o.pos[1] - y) ** 2,
    )
    if placed.pos[2] - placed.size[2] / 2 >= z + tray.size[2] / 2 - 0.001:
        robot.grasp(placed)
        robot.place_at(x, y)
