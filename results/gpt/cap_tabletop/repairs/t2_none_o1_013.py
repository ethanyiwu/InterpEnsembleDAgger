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

    x, y, _ = bowl.pos
    d = 0.525 * max(max(o.size[:2]) for o in blocks)
    offsets = [(0, 0)]
    if len(blocks) == 2:
        offsets = [(-d, 0), (d, 0)]
    elif len(blocks) > 2:
        offsets = [(-d, -d), (d, d), (-d, d), (d, -d)]

    radius = min(bowl.size[:2]) / 2
    fits = len(blocks) <= len(offsets) and all(
        (abs(dx) + o.size[0] / 2)**2 + (abs(dy) + o.size[1] / 2)**2 <= radius**2
        for o, (dx, dy) in zip(blocks, offsets)
    )
    for i, obj in enumerate(blocks):
        robot.grasp(obj)
        if fits:
            dx, dy = offsets[i]
            robot.place_at(x + dx, y + dy)
        else:
            robot.place_on(bowl)
