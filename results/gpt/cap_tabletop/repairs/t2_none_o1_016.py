def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects
                if o.category == "bowl" and "brown" in o.description.lower())
    cool = {"blue", "green", "cyan", "purple", "violet", "indigo",
            "teal", "turquoise", "aqua", "lavender"}
    blocks = [o for o in objects if o.category == "block"
              and cool.intersection(o.description.lower().replace("-", " ").split())]
    if not blocks:
        return

    width = max(o.size[0] for o in blocks)
    depth = max(o.size[1] for o in blocks)
    cols = min(2, len(blocks))
    rows = (len(blocks) + cols - 1) // cols
    offsets = [
        ((i % cols - (cols - 1) / 2) * (width + 0.004),
         (i // cols - (rows - 1) / 2) * (depth + 0.004))
        for i in range(len(blocks))
    ]
    rx, ry = bowl.size[0] / 2, bowl.size[1] / 2
    fits = all(((abs(x) + width / 2) / rx) ** 2
               + ((abs(y) + depth / 2) / ry) ** 2 < 1 for x, y in offsets)

    for block, (x, y) in zip(blocks, offsets):
        robot.grasp(block)
        if fits:
            robot.place_at(bowl.pos[0] + x, bowl.pos[1] + y)
        else:
            robot.place_on(bowl)
