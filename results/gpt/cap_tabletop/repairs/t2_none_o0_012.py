def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects
                if o.category == "bowl" and "brown" in o.description.lower())
    cool = {"blue", "green", "cyan", "purple", "violet", "indigo",
            "teal", "turquoise", "aqua", "lavender"}
    blocks = [o for o in objects if o.category == "block"
              and cool.intersection(o.description.lower().replace("-", " ").split())]
    if not blocks:
        return

    gap = 0.004
    width = sum(o.size[0] for o in blocks) + gap * (len(blocks) - 1)
    fits = (width <= 0.75 * bowl.size[0]
            and max(o.size[1] for o in blocks) <= 0.75 * bowl.size[1])
    x, y, _ = bowl.pos
    left = x - width / 2
    for block in blocks:
        robot.grasp(block)
        if fits:
            robot.place_at(left + block.size[0] / 2, y)
            left += block.size[0] + gap
        else:
            robot.place_on(bowl)
