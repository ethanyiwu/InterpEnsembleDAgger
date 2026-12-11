def program(robot):
    objects = robot.objects()
    bowl = next(obj for obj in objects
                if obj.category == "bowl" and "brown" in obj.description.lower().split())
    cool = {"blue", "cyan", "green", "purple"}
    blocks = [obj for obj in objects
              if obj.category == "block" and cool.intersection(obj.description.lower().split())]

    x, y, _ = bowl.pos
    d = 0.022
    offsets = [(-d, 0), (d, 0)] if len(blocks) == 2 else [
        (-d, -d), (d, d), (-d, d), (d, -d)
    ]
    for i, block in enumerate(blocks):
        robot.grasp(block)
        if len(blocks) == 1 or i >= len(offsets):
            robot.place_on(bowl)
        else:
            dx, dy = offsets[i]
            robot.place_at(x + dx, y + dy)
