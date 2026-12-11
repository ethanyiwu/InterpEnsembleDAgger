def program(robot):
    foods = (
        "cereal", "milk", "orange juice", "apple juice", "coffee", "tea",
        "bread", "toast", "oatmeal", "oats", "pancake", "pancakes",
        "waffle", "waffles", "egg", "eggs", "bacon", "yogurt",
        "bagel", "bagels", "croissant", "butter", "jam", "marmalade",
        "breakfast", "granola", "cream cheese",
    )

    def breakfast(obj):
        name = " " + obj.description.lower().replace("-", " ") + " "
        return obj.category != "basket" and any(f" {food} " in name for food in foods)

    objects = robot.objects()
    basket = next(obj for obj in objects if obj.category == "basket")

    def inside(obj):
        return all(
            abs(p - b) < size / 2
            for p, b, size in zip(obj.pos, basket.pos, basket.size)
        )

    for obj in sorted(filter(breakfast, objects), key=lambda obj: -obj.size[2]):
        if not inside(obj):
            robot.grasp(obj)
            robot.place_on(basket)

    items = list(filter(breakfast, robot.objects()))
    if all(map(inside, items)):
        return

    # Give each item its own spot over the basket opening.
    gap = 0.004
    bx, by, _ = basket.pos
    dx, dy, _ = basket.size
    rows, width = [[]], 0
    for obj in sorted(items, key=lambda obj: -obj.size[1]):
        w = obj.size[0]
        if w > dx - gap:
            return
        if width + w > dx - gap:
            rows.append([])
            width = 0
        rows[-1].append(obj)
        width += w + gap

    depths = [max(obj.size[1] for obj in row) for row in rows]
    depth = sum(depths) + gap * (len(rows) - 1)
    if depth > dy - gap:
        return

    targets = []
    y = by - depth / 2
    for row, d in zip(rows, depths):
        x = bx - (sum(obj.size[0] for obj in row) + gap * (len(row) - 1)) / 2
        for obj in row:
            w = obj.size[0]
            targets.append((obj, x + w / 2, y + d / 2))
            x += w + gap
        y += d + gap

    for obj, x, y in sorted(targets, key=lambda t: -t[0].pos[2]):
        robot.grasp(obj)
        robot.place_at(x, y)
