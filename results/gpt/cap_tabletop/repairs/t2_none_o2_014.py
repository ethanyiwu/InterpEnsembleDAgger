def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects
                if o.category == "bowl" and "brown" in o.description.lower())
    cool = {"blue", "green", "cyan", "purple", "violet", "indigo",
            "teal", "turquoise", "aqua", "lavender"}
    blocks = [o for o in objects if o.category == "block"
              and cool.intersection(o.description.lower().replace("-", " ").split())]

    slots = []
    if 2 <= len(blocks) <= 4:
        width = max(o.size[0] for o in blocks)
        depth = max(o.size[1] for o in blocks)
        dx = width + 0.002
        dy = depth + 0.002 if len(blocks) > 2 else 0
        if ((width + dx) / bowl.size[0])**2 + ((depth + dy) / bowl.size[1])**2 <= 1:
            slots = [(-dx / 2, -dy / 2), (dx / 2, -dy / 2),
                     (-dx / 2, dy / 2), (dx / 2, dy / 2)]

    for i, block in enumerate(blocks):
        robot.grasp(block)
        if slots:
            x, y = slots[i]
            robot.place_at(bowl.pos[0] + x, bowl.pos[1] + y)
        else:
            robot.place_on(bowl)
