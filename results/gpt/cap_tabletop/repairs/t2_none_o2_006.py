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
    spacing = max(o.size[1] for o in blocks) + 0.004
    if len(blocks) * spacing > 0.8 * bowl.size[1]:
        spacing = 0

    for i, block in enumerate(blocks):
        robot.grasp(block)
        robot.place_at(x, y + (i - (len(blocks) - 1) / 2) * spacing)
