def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects
                if o.category == "bowl" and "brown" in o.description.lower().split())
    cool = {"blue", "cyan", "green", "purple"}
    blocks = [o for o in objects if o.category == "block"
              and cool.intersection(o.description.lower().split())]
    if not blocks:
        return
    cols = math.ceil(math.sqrt(len(blocks)))
    rows = math.ceil(len(blocks) / cols)
    dx = max(b.size[0] for b in blocks)
    dy = max(b.size[1] for b in blocks)
    for i, block in enumerate(blocks):
        x = bowl.pos[0] + (i % cols - (cols - 1) / 2) * dx
        y = bowl.pos[1] + (i // cols - (rows - 1) / 2) * dy
        robot.grasp(block)
        robot.place_at(x, y)
