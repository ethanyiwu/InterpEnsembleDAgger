def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects
                if o.category == "bowl" and "brown" in o.description.lower().split())
    blocks = [o for o in objects if o.category == "block"
              and set(o.description.lower().split()) & {"blue", "cyan", "green", "purple"}]
    cols = math.ceil(math.sqrt(len(blocks)))
    rows = math.ceil(len(blocks) / cols) if cols else 0
    for i, block in enumerate(blocks):
        x = bowl.pos[0] + ((i % cols) - (cols - 1) / 2) * bowl.size[0] * 0.4 / max(1, cols - 1)
        y = bowl.pos[1] + ((i // cols) - (rows - 1) / 2) * bowl.size[1] * 0.4 / max(1, rows - 1)
        robot.grasp(block)
        robot.place_at(x, y)
