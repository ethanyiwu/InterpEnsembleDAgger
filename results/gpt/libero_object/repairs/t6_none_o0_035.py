def program(robot):
    foods = (
        "cereal|milk|orange juice|apple juice|coffee|tea|bread|toast|oatmeal|"
        "oats|pancake|pancakes|waffle|waffles|egg|eggs|bacon|yogurt|bagel|"
        "bagels|croissant|butter|jam|marmalade|breakfast|granola|cream cheese"
    ).split("|")

    def breakfast(obj):
        name = " ".join(obj.description.lower().replace("-", " ").split())
        return obj.category != "basket" and any(
            f" {food} " in f" {name} " for food in foods
        )

    def scene():
        objects = robot.objects()
        basket = next(obj for obj in objects if obj.category == "basket")
        items = sorted(filter(breakfast, objects), key=lambda obj: -obj.size[2])
        return basket, items

    basket, items = scene()
    for obj in items:
        robot.grasp(obj)
        basket = next(o for o in robot.objects() if o.category == "basket")
        robot.place_on(basket)

    basket, items = scene()
    bx, by, bz = basket.pos
    width, depth, height = basket.size
    if all(
        abs(obj.pos[0] - bx) + obj.size[0] / 2 <= width / 2
        and abs(obj.pos[1] - by) + obj.size[1] / 2 <= depth / 2
        and abs(obj.pos[2] - bz) <= height / 2
        for obj in items
    ):
        return

    left, right = bx - width / 2 + 0.008, bx + width / 2 - 0.008
    x, y = left, by - depth / 2 + 0.008
    row_depth = 0
    placements = []
    for obj in items:
        dx, dy, _ = obj.size
        if x + dx > right:
            x, y, row_depth = left, y + row_depth + 0.004, 0
        if x + dx > right or y + dy > by + depth / 2 - 0.008:
            return
        placements.append((obj, x + dx / 2, y + dy / 2))
        x += dx + 0.004
        row_depth = max(row_depth, dy)

    for obj, x, y in placements:
        robot.grasp(obj)
        robot.place_at(x, y)
