def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects if o.category == "bowl"
                and {"gray", "grey"} & set(o.description.lower().split()))
    warm = {"red", "orange", "yellow", "pink", "brown"}
    blocks = [o for o in objects if o.category == "block"
              and warm & set(o.description.lower().split())]
    if not blocks:
        return

    x, y, _ = bowl.pos
    spacing = max(max(o.size[:2]) for o in blocks) + 0.002
    offsets = {
        1: [(0, 0)],
        2: [(-0.5, 0), (0.5, 0)],
        3: [(-0.5, -0.3), (0.5, -0.3), (0, 0.7)],
        4: [(-0.5, -0.5), (0.5, -0.5), (-0.5, 0.5), (0.5, 0.5)],
    }.get(len(blocks))

    for i, block in enumerate(blocks):
        robot.grasp(block)
        if offsets is None:
            robot.place_on(bowl)
        else:
            dx, dy = offsets[i]
            robot.place_at(x + dx * spacing, y + dy * spacing)
