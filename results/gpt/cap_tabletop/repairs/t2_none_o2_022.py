def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects
                if o.category == "bowl" and "brown" in o.description.lower().split())
    cool = {"blue", "green", "cyan", "purple", "violet", "indigo",
            "teal", "turquoise", "aqua", "lavender"}
    blocks = [o for o in objects if o.category == "block"
              and cool.intersection(o.description.lower().replace("-", " ").split())]

    x, y, _ = bowl.pos
    dx = 0.17 * bowl.size[0] if len(blocks) > 1 else 0
    dy = 0.17 * bowl.size[1] if len(blocks) > 2 else 0
    spots = [(x - dx, y - dy), (x + dx, y - dy),
             (x - dx, y + dy), (x + dx, y + dy)]

    for i, block in enumerate(blocks):
        robot.grasp(block)
        robot.place_at(*spots[i % len(spots)])
