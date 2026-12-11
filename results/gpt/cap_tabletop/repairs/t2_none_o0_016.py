def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects
                if o.category == "bowl" and "brown" in o.description.lower())
    cool = {"blue", "green", "cyan", "purple", "violet", "indigo",
            "teal", "turquoise", "aqua", "lavender"}
    blocks = [o for o in objects if o.category == "block"
              and cool.intersection(o.description.lower().replace("-", " ").split())]

    if len(blocks) == 2:
        dx = max(o.size[0] for o in blocks)
        dy = max(o.size[1] for o in blocks)
        offset = dx / 2 + 0.001
        if ((dx + 2 * offset) / bowl.size[0]) ** 2 + (dy / bowl.size[1]) ** 2 < 1:
            x, y, _ = bowl.pos
            for block, target_x in zip(blocks, (x - offset, x + offset)):
                robot.grasp(block)
                robot.place_at(target_x, y)
            return

    for block in blocks:
        robot.grasp(block)
        robot.place_on(bowl)
