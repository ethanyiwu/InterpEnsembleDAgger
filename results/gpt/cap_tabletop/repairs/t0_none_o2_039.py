def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects if o.category == "bowl"
                and {"gray", "grey"}.intersection(o.description.lower().split()))
    warm = {"red", "orange", "yellow", "pink", "brown"}
    blocks = [o for o in objects if o.category == "block"
              and warm.intersection(o.description.lower().split())]

    if len(blocks) == 2:
        half_x = max(o.size[0] for o in blocks) / 2
        half_y = max(o.size[1] for o in blocks) / 2
        offset = half_x + 0.002
        rx, ry = bowl.size[0] / 2, bowl.size[1] / 2
        if ((offset + half_x) / rx) ** 2 + (half_y / ry) ** 2 < 1:
            x, y, _ = bowl.pos
            for block, dx in zip(blocks, (-offset, offset)):
                robot.grasp(block)
                robot.place_at(x + dx, y)
            return

    for block in blocks:
        robot.grasp(block)
        robot.place_on(bowl)
