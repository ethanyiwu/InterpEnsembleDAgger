def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects
                if o.category == "bowl" and "brown" in o.description.lower())
    cool = {"blue", "green", "cyan", "purple", "violet", "indigo",
            "teal", "turquoise", "aqua", "lavender"}
    blocks = [o for o in objects if o.category == "block"
              and cool.intersection(o.description.lower().replace("-", " ").split())]

    if len(blocks) == 2:
        offset = sum(o.size[0] for o in blocks) / 4 + 0.002
        width, depth, _ = bowl.size
        if all(((2 * offset + o.size[0]) / width) ** 2
               + (o.size[1] / depth) ** 2 < 1 for o in blocks):
            x, y, _ = bowl.pos
            for obj, dx in zip(blocks, (-offset, offset)):
                robot.grasp(obj)
                robot.place_at(x + dx, y)
            return

    for obj in blocks:
        robot.grasp(obj)
        robot.place_on(bowl)
