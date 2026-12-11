def program(robot):
    foods = (
        "cereal|milk|orange juice|apple juice|coffee|tea|bread|toast|oatmeal|"
        "oats|pancake|pancakes|waffle|waffles|egg|eggs|bacon|yogurt|bagel|"
        "bagels|croissant|butter|jam|marmalade|breakfast|granola|cream cheese"
    ).split("|")

    def breakfast(obj):
        name = " " + " ".join(obj.description.lower().replace("-", " ").split()) + " "
        return obj.category != "basket" and any(f" {food} " in name for food in foods)

    scene = robot.objects()
    basket = next(obj for obj in scene if obj.category == "basket")
    for obj in sorted(filter(breakfast, scene), key=lambda obj: obj.size[2], reverse=True):
        robot.grasp(obj)
        robot.place_on(basket)

    scene = robot.objects()
    basket = next(obj for obj in scene if obj.category == "basket")
    items = sorted(filter(breakfast, scene), key=lambda obj: obj.size[0], reverse=True)
    if all(
        all(abs(p - c) + s / 2 <= b / 2 + 0.005
            for p, c, s, b in zip(obj.pos, basket.pos, obj.size, basket.size))
        for obj in items
    ):
        return

    gap = 0.004
    layouts = []
    for split in range(1, len(items) + 1):
        columns = [col for col in (items[:split], items[split:]) if col]
        widths = [max(obj.size[0] for obj in col) for col in columns]
        depths = [sum(obj.size[1] + gap for obj in col) - gap for col in columns]
        width = sum(widths) + gap * (len(columns) - 1)
        if width + 2 * gap <= basket.size[0] and max(depths) + 2 * gap <= basket.size[1]:
            layouts.append((max(depths) * width, width, columns, widths, depths))
    if not layouts:
        return

    _, width, columns, widths, depths = min(layouts, key=lambda layout: layout[0])
    x = basket.pos[0] - width / 2
    placements = []
    for col, col_width, depth in zip(columns, widths, depths):
        y = basket.pos[1] - depth / 2
        for obj in col:
            placements.append((obj, x + col_width / 2, y + obj.size[1] / 2))
            y += obj.size[1] + gap
        x += col_width + gap

    for obj, x, y in sorted(placements, key=lambda entry: entry[0].pos[2], reverse=True):
        robot.grasp(obj)
        robot.place_at(x, y)
