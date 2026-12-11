def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects if o.category == "bowl"
                and {"gray", "grey"} & set(o.description.lower().split()))
    warm = {"red", "orange", "yellow", "pink", "brown"}
    blocks = [o for o in objects if o.category == "block"
              and warm & set(o.description.lower().split())]

    if len(blocks) == 2:
        dx = max(o.size[0] for o in blocks)
        dy = max(o.size[1] for o in blocks)
        offset = dx / 2 + 0.003
        radius = min(bowl.size[:2]) / 2 - 0.005
        if math.hypot(offset + dx / 2, dy / 2) < radius:
            x, y, _ = bowl.pos
            for block, shift in zip(blocks, (-offset, offset)):
                robot.grasp(block)
                robot.place_at(x + shift, y)
            return

    for block in blocks:
        robot.grasp(block)
        robot.place_on(bowl)
