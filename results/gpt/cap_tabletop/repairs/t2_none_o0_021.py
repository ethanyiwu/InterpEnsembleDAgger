def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects
                if o.category == "bowl" and "brown" in o.description.lower())
    cool = {"blue", "green", "cyan", "purple", "violet", "indigo",
            "teal", "turquoise", "aqua", "lavender"}
    blocks = [o for o in objects if o.category == "block"
              and cool.intersection(o.description.lower().replace("-", " ").split())]

    if len(blocks) == 2:
        offset = max(o.size[1] for o in blocks) / 2 + 0.004
        if all(math.hypot(o.size[0] / bowl.size[0],
                          (2 * offset + o.size[1]) / bowl.size[1]) < 0.9
               for o in blocks):
            x, y, _ = bowl.pos
            for block, dy in zip(blocks, (-offset, offset)):
                robot.grasp(block)
                robot.place_at(x, y + dy)
            return

    for block in blocks:
        robot.grasp(block)
        robot.place_on(bowl)
