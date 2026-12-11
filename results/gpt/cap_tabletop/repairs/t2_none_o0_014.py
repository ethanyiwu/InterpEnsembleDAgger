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

    dx = max(o.size[0] for o in blocks) / 2
    dy = max(o.size[1] for o in blocks) / 2
    sx = dx + 0.001 if len(blocks) > 1 else 0
    sy = dy + 0.001 if len(blocks) > 2 else 0
    fits = (len(blocks) <= 4
            and ((sx + dx) / (bowl.size[0] / 2)) ** 2
            + ((sy + dy) / (bowl.size[1] / 2)) ** 2 <= 1)
    x, y, _ = bowl.pos
    for i, block in enumerate(blocks):
        robot.grasp(block)
        if fits:
            robot.place_at(x + (sx if i % 2 else -sx),
                           y + (sy if i >= 2 else -sy))
        else:
            robot.place_on(bowl)
