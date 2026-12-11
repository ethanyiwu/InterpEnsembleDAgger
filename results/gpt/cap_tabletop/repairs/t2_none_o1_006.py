def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects
                if o.category == "bowl" and "brown" in o.description.lower())
    cool = {"blue", "green", "cyan", "purple", "violet", "indigo",
            "teal", "turquoise", "aqua", "lavender"}
    blocks = [o for o in objects if o.category == "block"
              and cool.intersection(o.description.lower().replace("-", " ").split())]

    if len(blocks) == 2:
        half_x = max(o.size[0] for o in blocks) / 2
        half_y = max(o.size[1] for o in blocks) / 2
        offset = half_y + 0.003
        # Leave clearance between the blocks and around the bowl rim.
        if (2 * half_x / bowl.size[0]) ** 2 + (
            2 * (offset + half_y) / bowl.size[1]
        ) ** 2 < 0.81:
            x, y, _ = bowl.pos
            blocks.sort(key=lambda o: o.pos[1])
            for obj, target_y in zip(blocks, (y - offset, y + offset)):
                robot.grasp(obj)
                robot.place_at(x, target_y)
            return

    for obj in blocks:
        robot.grasp(obj)
        robot.place_on(bowl)
