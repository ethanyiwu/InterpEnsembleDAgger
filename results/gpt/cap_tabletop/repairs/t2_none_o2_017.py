def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects
                if o.category == "bowl" and "brown" in o.description.lower())
    cool = {"blue", "green", "cyan", "purple", "violet", "indigo",
            "teal", "turquoise", "aqua", "lavender"}
    blocks = [o for o in objects if o.category == "block"
              and cool.intersection(o.description.lower().replace("-", " ").split())]

    x, y, _ = bowl.pos
    dx = bowl.size[0] / 6 if len(blocks) > 1 else 0
    dy = bowl.size[1] / 6 if len(blocks) > 2 else 0
    for i, block in enumerate(blocks):
        robot.grasp(block)
        robot.place_at(x + (dx if i % 2 else -dx),
                       y + (dy if i % 4 >= 2 else -dy))
