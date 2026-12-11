def program(robot):
    cool = {"blue", "cyan", "green", "purple", "teal", "violet",
            "indigo", "turquoise"}

    def is_cool_block(obj):
        return obj.category == "block" and cool.intersection(
            obj.description.lower().split()
        )

    objects = robot.objects()
    bowl = next((obj for obj in objects if obj.category == "bowl"
                 and "brown" in obj.description.lower().split()), None)
    if bowl is None:
        return

    blocks = sorted(filter(is_cool_block, objects),
                    key=lambda obj: obj.description, reverse=True)
    for block in blocks:
        robot.grasp(block)
        robot.place_on(bowl)

    x, y, z = bowl.pos
    width, depth, height = bowl.size
    blocks = sorted(filter(is_cool_block, robot.objects()),
                    key=lambda obj: obj.pos[2], reverse=True)
    if all(abs(b.pos[0] - x) + b.size[0] / 2 <= width / 2
           and abs(b.pos[1] - y) + b.size[1] / 2 <= depth / 2
           and b.pos[2] - b.size[2] / 2 <= z + height / 2 + 0.005
           for b in blocks):
        return

    spots = {
        1: [(0, 0)],
        2: [(-0.18, 0), (0.18, 0)],
        3: [(-0.18, -0.15), (0.18, -0.15), (0, 0.22)],
    }.get(len(blocks), [(-0.18, -0.18), (0.18, 0.18),
                        (-0.18, 0.18), (0.18, -0.18)])

    for i, block in enumerate(blocks):
        dx, dy = spots[i % len(spots)]
        robot.grasp(block)
        robot.place_at(x + dx * width, y + dy * depth)
