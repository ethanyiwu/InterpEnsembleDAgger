def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects if o.category == "bowl"
                and {"gray", "grey"} & set(o.description.lower().split()))
    warm = {"red", "orange", "yellow", "pink", "brown"}
    blocks = [o for o in objects if o.category == "block"
              and warm & set(o.description.lower().split())]

    layout = {
        2: [(-0.5, 0), (0.5, 0)],
        3: [(-0.5, 0.3), (0.5, 0.3), (0, -0.7)],
        4: [(-0.5, -0.5), (0.5, -0.5), (-0.5, 0.5), (0.5, 0.5)],
    }.get(len(blocks), [])
    if layout:
        width = max(o.size[0] for o in blocks)
        depth = max(o.size[1] for o in blocks)
        offsets = [(x * (width + 0.002), y * (depth + 0.002)) for x, y in layout]
        rx, ry = bowl.size[0] / 2, bowl.size[1] / 2
        if any(((abs(x) + width / 2) / rx) ** 2
               + ((abs(y) + depth / 2) / ry) ** 2 > 1 for x, y in offsets):
            layout = []

    for i, block in enumerate(blocks):
        robot.grasp(block)
        if layout:
            x, y = offsets[i]
            robot.place_at(bowl.pos[0] + x, bowl.pos[1] + y)
        else:
            robot.place_on(bowl)
