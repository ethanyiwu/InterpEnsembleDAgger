def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects
                if o.category == "bowl" and "brown" in o.description.lower().split())
    cool = {"blue", "green", "cyan", "purple", "violet", "indigo",
            "teal", "turquoise", "aqua", "lavender"}
    blocks = [o for o in objects if o.category == "block"
              and cool.intersection(o.description.lower().replace("-", " ").split())]

    if len(blocks) == 2:
        x, y, _ = bowl.pos
        offset = 0.55 * max(block.size[0] for block in blocks)
        if 2 * offset + max(block.size[0] for block in blocks) < bowl.size[0]:
            # Assumes place_at can settle a block into a bowl at the target coordinates.
            for block, dx in zip(blocks, (-offset, offset)):
                robot.grasp(block)
                robot.place_at(x + dx, y)
            return

    for block in blocks:
        robot.grasp(block)
        robot.place_on(bowl)
