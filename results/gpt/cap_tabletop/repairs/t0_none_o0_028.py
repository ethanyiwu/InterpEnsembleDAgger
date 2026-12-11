def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects if o.category == "bowl"
                and {"gray", "grey"} & set(o.description.lower().split()))
    warm = {"red", "orange", "yellow", "pink", "brown"}
    blocks = [o for o in objects if o.category == "block"
              and warm & set(o.description.lower().split())]

    if len(blocks) == 2:
        x, y, _ = bowl.pos
        offset = sum(o.size[0] for o in blocks) / 4 + 0.002
        half_width = offset + max(o.size[0] for o in blocks) / 2
        half_depth = max(o.size[1] for o in blocks) / 2
        if math.hypot(half_width, half_depth) < min(bowl.size[:2]) / 2:
            for block, dx in zip(blocks, (-offset, offset)):
                robot.grasp(block)
                robot.place_at(x + dx, y)
            return

    for block in blocks:
        robot.grasp(block)
        robot.place_on(bowl)
