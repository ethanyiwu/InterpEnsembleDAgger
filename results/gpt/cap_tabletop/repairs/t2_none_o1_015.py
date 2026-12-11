def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects
                if o.category == "bowl" and "brown" in o.description.lower())
    cool = {"blue", "green", "cyan", "purple", "violet", "indigo",
            "teal", "turquoise", "aqua", "lavender"}
    blocks = [o for o in objects if o.category == "block"
              and cool.intersection(o.description.lower().replace("-", " ").split())]

    layouts = {
        1: [(0, 0)],
        2: [(-1, 0), (1, 0)],
        3: [(-1, -0.75), (1, -0.75), (0, 1.25)],
        4: [(-1, -1), (1, 1), (-1, 1), (1, -1)],
    }
    slots = layouts.get(len(blocks))
    x, y, _ = bowl.pos
    width, depth, _ = bowl.size

    for i, block in enumerate(blocks):
        robot.grasp(block)
        if slots is None:
            robot.place_on(bowl)
        else:
            dx, dy = slots[i]
            robot.place_at(x + 0.17 * width * dx, y + 0.17 * depth * dy)
