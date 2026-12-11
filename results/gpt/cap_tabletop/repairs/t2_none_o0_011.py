def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects
                if o.category == "bowl" and "brown" in o.description.lower().split())
    cool = {"blue", "green", "cyan", "purple", "violet", "indigo",
            "teal", "turquoise", "aqua", "lavender"}
    blocks = [o for o in objects if o.category == "block"
              and cool.intersection(o.description.lower().replace("-", " ").split())]

    if len(blocks) == 2:
        axis = 0 if bowl.size[0] >= bowl.size[1] else 1
        cross = 1 - axis
        first, second = blocks
        gap = 0.004
        span = first.size[axis] + second.size[axis] + gap
        depth = max(first.size[cross], second.size[cross])
        if (span / bowl.size[axis])**2 + (depth / bowl.size[cross])**2 < 1:
            for block, offset in ((first, -(second.size[axis] + gap) / 2),
                                  (second, (first.size[axis] + gap) / 2)):
                xy = list(bowl.pos[:2])
                xy[axis] += offset
                robot.grasp(block)
                robot.place_at(*xy)
            return

    for block in blocks:
        robot.grasp(block)
        robot.place_on(bowl)
