def program(robot):
    objects = robot.objects()
    basket = next(obj for obj in objects if obj.category == "basket")
    breakfast = (
        "cereal|milk|orange juice|apple juice|coffee|tea|bread|toast|oatmeal|"
        "oats|pancake|pancakes|waffle|waffles|egg|eggs|bacon|yogurt|bagel|"
        "bagels|croissant|butter|jam|marmalade|breakfast|granola|cream cheese"
    ).split("|")

    def is_breakfast(obj):
        words = obj.description.lower().replace("-", " ").split()
        description = " " + " ".join(words) + " "
        return obj.category != "basket" and any(f" {item} " in description for item in breakfast)

    items = sorted(filter(is_breakfast, objects), key=lambda obj: -obj.size[2])
    bx, by, bz = basket.pos
    dx, dy, dz = basket.size
    gap = 0.008
    rows = []

    for obj in items:
        width = obj.size[0]
        if not rows or sum(o.size[0] + gap for o in rows[-1]) + width > dx - 2 * gap:
            rows.append([])
        rows[-1].append(obj)

    depths = [max(obj.size[1] for obj in row) for row in rows]
    depth = sum(depths) + gap * (len(rows) - 1)
    if len(items) > 1 and depth <= dy - 2 * gap and all(
        obj.size[0] <= dx - 2 * gap for obj in items
    ):
        placements = []
        y = by - depth / 2
        for row, row_depth in zip(rows, depths):
            width = sum(obj.size[0] for obj in row) + gap * (len(row) - 1)
            x = bx - width / 2
            for obj in row:
                placements.append((obj, x + obj.size[0] / 2, y + row_depth / 2))
                x += obj.size[0] + gap
            y += row_depth + gap

        for obj, x, y in reversed(placements):
            robot.grasp(obj)
            try:
                robot.place_at(x, y)
            except PrimitiveError:
                robot.place_on(basket)

        def inside(obj):
            x, y, z = obj.pos
            return abs(x - bx) < dx / 2 and abs(y - by) < dy / 2 and abs(z - bz) < dz / 2

        items = sorted(
            (obj for obj in robot.objects() if is_breakfast(obj) and not inside(obj)),
            key=lambda obj: -obj.size[2],
        )

    for obj in items:
        robot.grasp(obj)
        robot.place_on(basket)
