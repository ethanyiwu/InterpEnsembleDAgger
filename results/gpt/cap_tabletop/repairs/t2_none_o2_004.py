def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects
                if o.category == "bowl" and "brown" in o.description.lower())
    cool = {"blue", "green", "cyan", "purple", "violet", "indigo",
            "teal", "turquoise", "aqua", "lavender"}
    blocks = [o for o in objects if o.category == "block"
              and cool.intersection(o.description.lower().replace("-", " ").split())]

    x, y, _ = bowl.pos
    for i, block in enumerate(blocks):
        row, col = divmod(i % 4, 2)
        dx = (2 * col - 1) * bowl.size[0] / 6 if len(blocks) > 1 else 0
        dy = (2 * row - 1) * bowl.size[1] / 6 if len(blocks) > 2 else 0
        robot.grasp(block)
        robot.place_at(x + dx, y + dy)
