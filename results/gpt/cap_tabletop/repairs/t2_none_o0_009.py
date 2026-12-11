def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects
                if o.category == "bowl" and "brown" in o.description.lower().split())
    cool = {"blue", "green", "cyan", "purple", "violet", "indigo",
            "teal", "turquoise", "aqua", "lavender"}
    blocks = [o for o in objects if o.category == "block"
              and cool.intersection(o.description.lower().replace("-", " ").split())]
    if not blocks:
        return

    x, y, _ = bowl.pos
    width, depth, _ = bowl.size
    spacing = max(max(o.size[:2]) for o in blocks) + 0.002
    rows = (len(blocks) + 1) // 2
    fits = (2 * spacing / width) ** 2 + (rows * spacing / depth) ** 2 <= 1

    for i, block in enumerate(blocks):
        robot.grasp(block)
        if len(blocks) > 1 and fits:
            robot.place_at(x + (i % 2 - 0.5) * spacing,
                           y + (i // 2 - (rows - 1) / 2) * spacing)
        else:
            robot.place_on(bowl)
