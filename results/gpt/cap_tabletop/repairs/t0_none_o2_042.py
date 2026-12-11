def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects if o.category == "bowl"
                and {"gray", "grey"}.intersection(o.description.lower().split()))
    warm = {"red", "orange", "yellow", "pink", "brown"}
    blocks = [o for o in objects if o.category == "block"
              and warm.intersection(o.description.lower().split())]
    offsets = {
        2: [(-1, 0), (1, 0)],
        3: [(-1, -0.6), (1, -0.6), (0, 1.4)],
        4: [(-1, -1), (1, -1), (-1, 1), (1, 1)],
    }.get(len(blocks))

    x, y, _ = bowl.pos
    spacing = max((max(o.size[:2]) for o in blocks), default=0) / 2 + 0.002
    for i, block in enumerate(blocks):
        robot.grasp(block)
        if offsets:
            dx, dy = offsets[i]
            robot.place_at(x + dx * spacing, y + dy * spacing)
        else:
            robot.place_on(bowl)
