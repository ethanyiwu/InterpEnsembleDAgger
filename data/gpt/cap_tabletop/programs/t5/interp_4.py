def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects
                if o.category == "bowl" and "blue" in o.description.lower().split())
    blocks = [o for o in objects
              if o.category == "block" and "yellow" in o.description.lower().split()]
    if not blocks:
        return
    cols = math.ceil(math.sqrt(len(blocks)))
    rows = math.ceil(len(blocks) / cols)
    dx = max(o.size[0] for o in blocks) + 0.001
    dy = max(o.size[1] for o in blocks) + 0.001
    for i, block in enumerate(blocks):
        robot.grasp(block)
        robot.place_at(bowl.pos[0] + (i % cols - (cols - 1) / 2) * dx,
                       bowl.pos[1] + (i // cols - (rows - 1) / 2) * dy)
