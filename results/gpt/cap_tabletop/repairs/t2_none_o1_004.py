def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects
                if o.category == "bowl" and "brown" in o.description.lower())
    cool = {"blue", "green", "cyan", "purple", "violet", "indigo",
            "teal", "turquoise", "aqua", "lavender"}
    blocks = [o for o in objects if o.category == "block"
              and cool.intersection(o.description.lower().replace("-", " ").split())]

    if len(blocks) == 2:
        half_x = max(o.size[0] for o in blocks) / 2
        half_y = max(o.size[1] for o in blocks) / 2
        offset = half_x + 0.002
        if math.hypot(offset + half_x, half_y) < min(bowl.size[:2]) / 2:
            x, y, _ = bowl.pos
            for block, dx in zip(blocks, (-offset, offset)):
                robot.grasp(block)
                robot.place_at(x + dx, y)
            return

    for block in blocks:
        robot.grasp(block)
        robot.place_on(bowl)
