def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects
                if o.category == "bowl" and "brown" in o.description.lower())
    cool = {"blue", "green", "cyan", "purple", "violet", "indigo",
            "teal", "turquoise", "aqua", "lavender"}
    blocks = [o for o in objects if o.category == "block"
              and cool.intersection(o.description.lower().replace("-", " ").split())]
    x, y, _ = bowl.pos
    if len(blocks) <= 1:
        spots = [(0, 0)]
    elif len(blocks) == 2:
        spots = [(-0.022, 0), (0.022, 0)]
    else:
        spots = [(dx, dy) for dx in (-0.021, 0.021)
                 for dy in (-0.021, 0.021)]

    for i, block in enumerate(blocks):
        dx, dy = spots[i % len(spots)]
        robot.grasp(block)
        robot.place_at(x + dx, y + dy)
