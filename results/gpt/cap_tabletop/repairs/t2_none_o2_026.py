def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects
                if o.category == "bowl" and "brown" in o.description.lower())
    cool = {"blue", "green", "cyan", "purple", "violet", "indigo",
            "teal", "turquoise", "aqua", "lavender"}
    blocks = [o for o in objects if o.category == "block"
              and cool.intersection(o.description.lower().replace("-", " ").split())]

    axis = int(bowl.size[1] > bowl.size[0])
    spacing = 0
    if len(blocks) > 1:
        width = max(o.size[axis] for o in blocks)
        depth = max(o.size[1 - axis] for o in blocks)
        pitch = width + 0.002
        span = width + (len(blocks) - 1) * pitch
        if (span / bowl.size[axis]) ** 2 + (depth / bowl.size[1 - axis]) ** 2 < 0.9 ** 2:
            spacing = pitch

    for i, block in enumerate(blocks):
        robot.grasp(block)
        if spacing:
            xy = list(bowl.pos[:2])
            xy[axis] += (i - (len(blocks) - 1) / 2) * spacing
            robot.place_at(*xy)
        else:
            robot.place_on(bowl)
