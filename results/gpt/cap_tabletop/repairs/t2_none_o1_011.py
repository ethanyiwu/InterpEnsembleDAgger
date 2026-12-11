def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects
                if o.category == "bowl" and "brown" in o.description.lower())
    cool = {"blue", "green", "cyan", "purple", "violet", "indigo",
            "teal", "turquoise", "aqua", "lavender"}
    blocks = [o for o in objects if o.category == "block"
              and cool.intersection(o.description.lower().replace("-", " ").split())]

    x, y, _ = bowl.pos
    use_slots = False
    if 2 <= len(blocks) <= 4:
        dx = max(o.size[0] for o in blocks)
        dy = max(o.size[1] for o in blocks)
        step_x = dx + 0.002
        step_y = dy + 0.002 if len(blocks) > 2 else 0
        use_slots = (((dx + step_x) / bowl.size[0]) ** 2
                     + ((dy + step_y) / bowl.size[1]) ** 2 < 1)

    for i, block in enumerate(blocks):
        robot.grasp(block)
        if use_slots:
            row, col = divmod(i, 2)
            robot.place_at(x + (col - 0.5) * step_x,
                           y + (row - 0.5) * step_y)
        else:
            robot.place_on(bowl)
