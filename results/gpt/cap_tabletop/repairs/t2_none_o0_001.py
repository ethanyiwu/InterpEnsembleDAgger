def program(robot):
    objects = robot.objects()
    cool = {"blue", "green", "cyan", "purple", "violet", "indigo",
            "teal", "turquoise", "aqua", "lavender"}
    blocks = [o for o in objects if o.category == "block"
              and cool.intersection(o.description.lower().replace("-", " ").split())]
    if not blocks:
        return

    bowl = next(o for o in objects
                if o.category == "bowl" and "brown" in o.description.lower().split())
    x, y, _ = bowl.pos
    cols = math.ceil(math.sqrt(len(blocks)))
    rows = (len(blocks) + cols - 1) // cols
    dx = max(o.size[0] for o in blocks) + 0.004
    dy = max(o.size[1] for o in blocks) + 0.004
    fits = (cols * dx / bowl.size[0])**2 + (rows * dy / bowl.size[1])**2 <= 1

    for i, block in enumerate(blocks):
        robot.grasp(block)
        if fits:
            row, col = divmod(i, cols)
            robot.place_at(x + (col - (cols - 1) / 2) * dx,
                           y + (row - (rows - 1) / 2) * dy)
        else:
            robot.place_on(bowl)
