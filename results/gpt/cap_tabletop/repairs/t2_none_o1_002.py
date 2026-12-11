def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects
                if o.category == "bowl" and "brown" in o.description.lower())
    cool = {"blue", "green", "cyan", "purple", "violet", "indigo",
            "teal", "turquoise", "aqua", "lavender"}
    blocks = [o for o in objects if o.category == "block"
              and cool.intersection(o.description.lower().replace("-", " ").split())]

    slots = {
        2: [(-0.5, 0), (0.5, 0)],
        3: [(-0.5, -1/3), (0.5, -1/3), (0, 2/3)],
        4: [(-0.5, -0.5), (0.5, -0.5), (-0.5, 0.5), (0.5, 0.5)],
    }.get(len(blocks), [])
    if slots:
        dx = max(o.size[0] for o in blocks) + 0.004
        dy = max(o.size[1] for o in blocks) + 0.004
        slots = [(a * dx, b * dy) for a, b in slots]
        fits = all(((2 * abs(x) + o.size[0]) / bowl.size[0]) ** 2
                   + ((2 * abs(y) + o.size[1]) / bowl.size[1]) ** 2 <= 1
                   for o, (x, y) in zip(blocks, slots))
        if fits:
            for o, (x, y) in zip(blocks, slots):
                robot.grasp(o)
                robot.place_at(bowl.pos[0] + x, bowl.pos[1] + y)
            return

    for o in blocks:
        robot.grasp(o)
        robot.place_on(bowl)
