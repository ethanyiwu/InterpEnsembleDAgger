def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects
                if o.category == "bowl" and "brown" in o.description.lower())
    cool = {"blue", "green", "cyan", "purple", "violet", "indigo",
            "teal", "turquoise", "aqua", "lavender"}
    blocks = [o for o in objects if o.category == "block"
              and cool.intersection(o.description.lower().replace("-", " ").split())]
    x, y, _ = bowl.pos
    gaps = len(blocks) - 1
    for i, block in enumerate(blocks):
        offset = 0.34 * bowl.size[0] * (i / max(1, gaps) - 0.5) if gaps else 0
        robot.grasp(block)
        robot.place_at(x + offset, y)
