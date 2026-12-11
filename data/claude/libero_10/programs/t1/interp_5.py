def program(robot):
    objs = robot.objects()

    def find(key):
        for o in objs:
            if key in o.description.lower() or key in o.category.lower().replace("_", " "):
                return o
        return None

    basket = find("basket")
    items = [find("cream cheese"), find("butter")]

    bx, by, _ = basket.pos
    sx, sy, _ = basket.size
    if sx >= sy:
        axis, half = (1.0, 0.0), sx / 2
    else:
        axis, half = (0.0, 1.0), sy / 2
    off = half * 0.45
    spots = [(bx + axis[0] * off, by + axis[1] * off),
             (bx - axis[0] * off, by - axis[1] * off)]

    for item, (x, y) in zip(items, spots):
        for _ in range(3):
            try:
                robot.grasp(item)
                break
            except PrimitiveError:
                continue
        robot.place_at(x, y)
