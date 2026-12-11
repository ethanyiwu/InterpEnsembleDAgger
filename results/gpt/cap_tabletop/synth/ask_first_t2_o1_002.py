def program(robot):
    objects = robot.objects()
    bowl = next(obj for obj in objects
                if obj.category == "bowl" and "brown" in obj.description.lower().split())
    cool = {"blue", "cyan", "green", "purple"}
    blocks = [obj for obj in objects if obj.category == "block"
              and cool.intersection(obj.description.lower().split())]
    x, y, _ = bowl.pos
    dx, dy, _ = bowl.size
    for i, block in enumerate(blocks):
        robot.grasp(block)
        if len(blocks) == 1:
            robot.place_at(x, y)
        else:
            robot.place_at(x + (2 * (i % 2) - 1) * dx / 6,
                           y + (2 * ((i // 2) % 2) - 1) * dy / 6)
