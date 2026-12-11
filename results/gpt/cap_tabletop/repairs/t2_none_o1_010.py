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

    cols = math.ceil(math.sqrt(len(blocks)))
    rows = math.ceil(len(blocks) / cols)
    dx = max(o.size[0] for o in blocks) + 0.002
    dy = max(o.size[1] for o in blocks) + 0.002
    offsets = [((i % cols - (cols - 1) / 2) * dx,
                (i // cols - (rows - 1) / 2) * dy)
               for i in range(len(blocks))]
    sx, sy, _ = bowl.size
    fits = all(((2 * abs(x) + o.size[0]) / sx) ** 2
               + ((2 * abs(y) + o.size[1]) / sy) ** 2 <= 1
               for o, (x, y) in zip(blocks, offsets))

    bx, by, _ = bowl.pos
    for obj, (x, y) in zip(blocks, offsets):
        robot.grasp(obj)
        if fits:
            robot.place_at(bx + x, by + y)
        else:
            robot.place_on(bowl)
