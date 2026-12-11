def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects
                if o.category == "bowl" and "brown" in o.description.lower().split())
    cool = {"blue", "green", "cyan", "purple", "violet", "indigo",
            "teal", "turquoise", "aqua", "lavender"}
    blocks = [o for o in objects if o.category == "block"
              and cool.intersection(o.description.lower().replace("-", " ").split())]
    if not blocks:
        return

    layouts = {
        1: [(0, 0)],
        2: [(-0.55, 0), (0.55, 0)],
        3: [(0, -0.72), (-0.55, 0.36), (0.55, 0.36)],
        4: [(-0.53, -0.53), (0.53, 0.53), (-0.53, 0.53), (0.53, -0.53)],
    }
    spots = layouts[min(len(blocks), 4)]
    dx = max(o.size[0] for o in blocks)
    dy = max(o.size[1] for o in blocks)
    x, y, _ = bowl.pos
    for i, block in enumerate(blocks):
        u, v = spots[i % len(spots)]
        robot.grasp(block)
        robot.place_at(x + u * dx, y + v * dy)
