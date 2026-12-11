def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects
                if o.category == "bowl" and "brown" in o.description.lower())
    cool = {"blue", "green", "cyan", "purple", "violet", "indigo",
            "teal", "turquoise", "aqua", "lavender"}
    blocks = [o for o in objects if o.category == "block"
              and cool.intersection(o.description.lower().replace("-", " ").split())]

    slots = {
        1: ((0, 0),),
        2: ((-1, 0), (1, 0)),
        3: ((-1, -0.6), (1, -0.6), (0, 1.4)),
    }.get(len(blocks), ((-1, -1), (1, -1), (-1, 1), (1, 1)))
    x, y, _ = bowl.pos
    spacing = min(bowl.size[:2]) / 6
    for i, block in enumerate(blocks):
        dx, dy = slots[i % len(slots)]
        robot.grasp(block)
        robot.place_at(x + dx * spacing, y + dy * spacing)
