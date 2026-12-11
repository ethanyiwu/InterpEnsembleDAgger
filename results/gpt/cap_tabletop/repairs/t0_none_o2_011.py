def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects if o.category == "bowl"
                and {"gray", "grey"}.intersection(o.description.lower().split()))
    warm = {"red", "orange", "yellow", "pink", "brown"}
    blocks = [o for o in objects if o.category == "block"
              and warm.intersection(o.description.lower().split())]
    slots = {
        2: [(-0.5, 0), (0.5, 0)],
        3: [(-0.5, -1/3), (0.5, -1/3), (0, 2/3)],
        4: [(-0.5, -0.5), (0.5, -0.5), (-0.5, 0.5), (0.5, 0.5)],
    }.get(len(blocks), [])
    if slots:
        dx = max(o.size[0] for o in blocks)
        dy = max(o.size[1] for o in blocks)
        offsets = [(x * (dx + 0.002), y * (dy + 0.002)) for x, y in slots]
        rx, ry = bowl.size[0] / 2, bowl.size[1] / 2
        if all(((abs(x) + dx / 2) / rx)**2 + ((abs(y) + dy / 2) / ry)**2 < 1
               for x, y in offsets):
            bx, by, _ = bowl.pos
            for block, (x, y) in zip(blocks, offsets):
                robot.grasp(block)
                robot.place_at(bx + x, by + y)
            return
    for block in blocks:
        robot.grasp(block)
        robot.place_on(bowl)
