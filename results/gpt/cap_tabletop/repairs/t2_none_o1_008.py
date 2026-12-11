def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects
                if o.category == "bowl" and "brown" in o.description.lower())
    cool = {"blue", "green", "cyan", "purple", "violet", "indigo",
            "teal", "turquoise", "aqua", "lavender"}
    blocks = [o for o in objects if o.category == "block"
              and cool.intersection(o.description.lower().replace("-", " ").split())]

    axis = 0 if bowl.size[0] >= bowl.size[1] else 1
    widths = [block.size[axis] + 0.002 for block in blocks]
    span = sum(widths)
    spread = len(blocks) > 1 and span <= 0.9 * bowl.size[axis]
    edge = bowl.pos[axis] - span / 2

    for block, width in zip(blocks, widths):
        robot.grasp(block)
        if spread:
            target = list(bowl.pos[:2])
            target[axis] = edge + width / 2
            robot.place_at(*target)
            edge += width
        else:
            robot.place_on(bowl)
