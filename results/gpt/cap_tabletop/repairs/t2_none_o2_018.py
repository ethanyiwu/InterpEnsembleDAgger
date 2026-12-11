def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects
                if o.category == "bowl" and "brown" in o.description.lower().split())
    cool = {"blue", "green", "cyan", "purple", "violet", "indigo",
            "teal", "turquoise", "aqua", "lavender"}
    blocks = [o for o in objects if o.category == "block"
              and cool.intersection(o.description.lower().replace("-", " ").split())]

    x, y, _ = bowl.pos
    count = len(blocks)
    radius = min(bowl.size[:2]) * {1: 0, 2: 0.18}.get(count, 0.25)
    phase = math.pi / 4 if count == 4 else 0
    for i, block in enumerate(blocks):
        angle = phase + 2 * math.pi * i / count
        robot.grasp(block)
        robot.place_at(x + radius * math.cos(angle), y + radius * math.sin(angle))
