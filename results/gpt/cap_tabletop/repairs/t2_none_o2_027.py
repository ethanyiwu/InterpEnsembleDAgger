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
    depth = max(o.size[1] for o in blocks)
    fits = (width / bowl.size[0]) ** 2 + (depth / bowl.size[1]) ** 2 <= 0.9 ** 2
    x = bowl.pos[0] - width / 2
    for block in blocks:
        robot.grasp(block)
        if len(blocks) > 1 and fits:
            robot.place_at(x + block.size[0] / 2, bowl.pos[1])
            x += block.size[0] + gap
        else:
            robot.place_on(bowl)
