def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects if o.category == "bowl"
                and {"gray", "grey"}.intersection(o.description.lower().split()))
    warm = {"red", "orange", "yellow", "pink", "brown"}
    blocks = [o for o in objects if o.category == "block"
              and warm.intersection(o.description.lower().split())]
    if not blocks:
        return

    x, y, _ = bowl.pos
    rx, ry = bowl.size[0] / 2, bowl.size[1] / 2
    dx = (max(o.size[0] for o in blocks) + 0.001) / 2
    dy = (max(o.size[1] for o in blocks) + 0.001) / 2
    slots = {
        1: [(0, 0)],
        2: [(-dx, 0), (dx, 0)],
        3: [(-dx, -dy), (dx, -dy), (0, dy)],
        4: [(-dx, -dy), (dx, -dy), (-dx, dy), (dx, dy)],
    }[min(len(blocks), 4)]

    for i, block in enumerate(blocks):
        robot.grasp(block)
        if i < len(slots):
            ox, oy = slots[i]
            edge_x = abs(ox) + block.size[0] / 2
            edge_y = abs(oy) + block.size[1] / 2
            if (edge_x / rx) ** 2 + (edge_y / ry) ** 2 < 1:
                robot.place_at(x + ox, y + oy)
                continue
        robot.place_on(bowl)
