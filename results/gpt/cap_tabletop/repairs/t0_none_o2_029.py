def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects if o.category == "bowl"
                and {"gray", "grey"}.intersection(o.description.lower().split()))
    warm = {"red", "orange", "yellow", "pink", "brown"}
    blocks = [o for o in objects if o.category == "block"
              and warm.intersection(o.description.lower().split())]

    if 2 <= len(blocks) <= 4:
        hx = max(o.size[0] for o in blocks) / 2
        hy = max(o.size[1] for o in blocks) / 2
        dx = hx + 0.002
        dy = hy + 0.002 if len(blocks) > 2 else 0
        radius = min(bowl.size[:2]) / 2
        if (dx + hx) ** 2 + (dy + hy) ** 2 < radius ** 2:
            x, y, _ = bowl.pos
            offsets = [(-dx, -dy), (dx, -dy), (-dx, dy), (dx, dy)]
            for block, (ox, oy) in zip(blocks, offsets):
                robot.grasp(block)
                robot.place_at(x + ox, y + oy)
            return

    for block in blocks:
        robot.grasp(block)
        robot.place_on(bowl)
