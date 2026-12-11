def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects
                if o.category == "bowl" and "brown" in o.description.lower())
    cool = ("blue", "cyan", "teal", "turquoise", "green", "purple",
            "violet", "lavender", "lilac", "pink", "magenta", "gray", "grey")
    warm = ("warm", "olive", "lime", "chartreuse", "yellowish", "yellow-green",
            "coral", "salmon", "peach", "taupe", "greige", "brownish")
    blocks = [o for o in objects if o.category == "block"
              and any(c in o.description.lower() for c in cool)
              and not any(c in o.description.lower() for c in warm)]
    if not blocks:
        return
    columns = math.ceil(math.sqrt(len(blocks)))
    rows = math.ceil(len(blocks) / columns)
    dx = max(o.size[0] for o in blocks) + 0.001
    dy = max(o.size[1] for o in blocks) + 0.001
    for i, block in enumerate(blocks):
        row, column = divmod(i, columns)
        count = min(columns, len(blocks) - row * columns)
        robot.grasp(block)
        robot.place_at(bowl.pos[0] + (column - (count - 1) / 2) * dx,
                       bowl.pos[1] + (row - (rows - 1) / 2) * dy)
