def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects
                if o.category == "bowl" and "brown" in o.description.lower())
    cool = {"blue", "green", "cyan", "purple", "violet", "indigo",
            "teal", "turquoise", "aqua", "lavender"}
    blocks = [o for o in objects if o.category == "block"
              and cool.intersection(o.description.lower().replace("-", " ").split())]

    x, y, _ = bowl.pos
    offsets = []
    if 2 <= len(blocks) <= 4:
        dx = (max(o.size[0] for o in blocks) + 0.004) / 2
        dy = (max(o.size[1] for o in blocks) + 0.004) / 2
        offsets = {
            2: [(-dx, 0), (dx, 0)],
            3: [(-dx, -dy), (dx, -dy), (0, dy)],
            4: [(-dx, -dy), (dx, -dy), (-dx, dy), (dx, dy)],
        }[len(blocks)]
        if any(((2 * abs(u) + o.size[0]) / bowl.size[0]) ** 2
               + ((2 * abs(v) + o.size[1]) / bowl.size[1]) ** 2 >= 1
               for o, (u, v) in zip(blocks, offsets)):
            offsets = []

    for i, block in enumerate(blocks):
        robot.grasp(block)
        if offsets:
            u, v = offsets[i]
            robot.place_at(x + u, y + v)
        else:
            robot.place_on(bowl)
