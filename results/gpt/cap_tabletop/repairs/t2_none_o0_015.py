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

    cols = min(2, len(blocks))
    rows = (len(blocks) + cols - 1) // cols
    dx = max(o.size[0] for o in blocks) + 0.004
    dy = max(o.size[1] for o in blocks) + 0.004
    x, y, _ = bowl.pos
    width, depth, _ = bowl.size
    fits = (cols * dx / width)**2 + (rows * dy / depth)**2 <= 1

    for i, block in enumerate(blocks):
        robot.grasp(block)
        if fits:
            robot.place_at(x + (i % cols - (cols - 1) / 2) * dx,
                           y + (i // cols - (rows - 1) / 2) * dy)
        else:
            robot.place_on(bowl)
