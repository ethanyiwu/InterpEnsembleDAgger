def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects
                if o.category == "bowl" and "brown" in o.description.lower())
    cool = {"blue", "green", "cyan", "purple", "violet", "indigo",
            "teal", "turquoise", "aqua", "lavender"}
    blocks = [o for o in objects if o.category == "block"
              and cool.intersection(o.description.lower().replace("-", " ").split())]

    offsets = {
        2: [(-0.5, 0), (0.5, 0)],
        3: [(-0.5, 1/3), (0.5, 1/3), (0, -2/3)],
        4: [(-0.5, -0.5), (-0.5, 0.5), (0.5, -0.5), (0.5, 0.5)],
    }.get(len(blocks))

    width = max((max(o.size[:2]) for o in blocks), default=0)
    spacing = width + 0.002
    radius = min(bowl.size[:2]) / 2
    if offsets and any(math.hypot(abs(dx) * spacing + width / 2,
                                  abs(dy) * spacing + width / 2) > radius
                       for dx, dy in offsets):
        offsets = None

    x, y, _ = bowl.pos
    for i, block in enumerate(blocks):
        robot.grasp(block)
        if offsets:
            dx, dy = offsets[i]
            robot.place_at(x + dx * spacing, y + dy * spacing)
        else:
            robot.place_on(bowl)
