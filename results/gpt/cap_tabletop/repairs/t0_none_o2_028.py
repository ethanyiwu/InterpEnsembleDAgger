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
    width, depth, _ = bowl.size
    dx = 0.525 * max(o.size[0] for o in blocks)
    dy = 0.525 * max(o.size[1] for o in blocks)
    offsets = [(0, 0)] if len(blocks) == 1 else [(-dx, 0), (dx, 0)]
    if len(blocks) > 2:
        offsets = [(-dx, -dy), (dx, -dy), (-dx, dy), (dx, dy)]

    for i, block in enumerate(blocks):
        robot.grasp(block)
        if i < len(offsets):
            ox, oy = offsets[i]
            edge_x = (2 * abs(ox) + block.size[0]) / width
            edge_y = (2 * abs(oy) + block.size[1]) / depth
            if edge_x**2 + edge_y**2 <= 1:
                robot.place_at(x + ox, y + oy)
                continue
        robot.place_on(bowl)
