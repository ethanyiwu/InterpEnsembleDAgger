def program(robot):
    cool = {"blue", "cyan", "green", "purple", "teal", "violet",
            "indigo", "turquoise"}

    def is_cool_block(obj):
        return obj.category == "block" and bool(
            cool.intersection(obj.description.lower().split())
        )

    objects = robot.objects()
    bowl = next((obj for obj in objects if obj.category == "bowl"
                 and "brown" in obj.description.lower().split()), None)
    blocks = sorted(filter(is_cool_block, objects),
                    key=lambda obj: obj.description, reverse=True)
    if bowl is None or not blocks:
        return

    x, y, z = bowl.pos
    width, depth, height = bowl.size
    dx = max(block.size[0] for block in blocks) + 0.002
    dy = max(block.size[1] for block in blocks) + 0.002
    spots = {
        2: [(-0.5, 0), (0.5, 0)],
        3: [(-0.5, -1/3), (0.5, -1/3), (0, 2/3)],
    }.get(len(blocks), [(-0.5, -0.5), (0.5, -0.5),
                        (-0.5, 0.5), (0.5, 0.5)])

    for i, block in enumerate(blocks):
        robot.grasp(block)
        if len(blocks) == 1 or i >= len(spots):
            robot.place_on(bowl)
        else:
            sx, sy = spots[i]
            robot.place_at(x + sx * dx, y + sy * dy)

    for block in filter(is_cool_block, robot.objects()):
        bx, by, bz = block.pos
        if (abs(bx - x) + block.size[0] / 2 > width / 2
                or abs(by - y) + block.size[1] / 2 > depth / 2
                or bz - block.size[2] / 2 > z + height / 2 + 0.005):
            robot.grasp(block)
            robot.place_on(bowl)
