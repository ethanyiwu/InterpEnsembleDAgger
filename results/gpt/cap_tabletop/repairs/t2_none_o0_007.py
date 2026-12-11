def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects
                if o.category == "bowl" and "brown" in o.description.lower())
    cool = {"blue", "green", "cyan", "purple", "violet", "indigo",
            "teal", "turquoise", "aqua", "lavender"}
    blocks = [o for o in objects if o.category == "block"
              and cool.intersection(o.description.lower().replace("-", " ").split())]

    gap = 0.004
    span = sum(o.size[0] for o in blocks) + gap * (len(blocks) - 1)
    use_offsets = len(blocks) > 1 and span <= 0.75 * bowl.size[0]
    x, y, _ = bowl.pos
    left = x - span / 2

    for block in blocks:
        width = block.size[0]
        robot.grasp(block)
        if use_offsets:
            robot.place_at(left + width / 2, y)
            left += width + gap
        else:
            robot.place_on(bowl)
