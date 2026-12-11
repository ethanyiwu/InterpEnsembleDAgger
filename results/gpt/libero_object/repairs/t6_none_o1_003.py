def program(robot):
    breakfast = (
        "cereal", "milk", "orange juice", "apple juice", "coffee", "tea",
        "bread", "toast", "oatmeal", "oats", "pancake", "pancakes",
        "waffle", "waffles", "egg", "eggs", "bacon", "yogurt",
        "bagel", "bagels", "croissant", "butter", "jam", "marmalade",
        "breakfast", "granola", "cream cheese",
    )

    def is_breakfast(obj):
        description = " " + obj.description.lower().replace("-", " ") + " "
        return obj.category != "basket" and any(
            f" {item} " in description for item in breakfast
        )

    objects = robot.objects()
    basket = next(obj for obj in objects if obj.category == "basket")
    items = sorted(filter(is_breakfast, objects), key=lambda obj: -obj.size[2])
    for obj in items:
        robot.grasp(obj)
        robot.place_on(basket)

    objects = robot.objects()
    basket = next(obj for obj in objects if obj.category == "basket")
    bx, by, bz = basket.pos
    hx, hy, hz = (size / 2 for size in basket.size)
    items = sorted(filter(is_breakfast, objects), key=lambda obj: -obj.pos[2])
    if all(abs(obj.pos[0] - bx) < hx and abs(obj.pos[1] - by) < hy
           and abs(obj.pos[2] - bz) < hz for obj in items):
        return

    margin = 0.012
    left = bx - hx + margin
    x, y = left, by - hy + margin
    row_depth = 0
    placements = []
    for obj in items:
        dx, dy, _ = obj.size
        if x + dx > bx + hx - margin:
            x, y = left, y + row_depth + margin
            row_depth = 0
        if x + dx > bx + hx - margin or y + dy > by + hy - margin:
            return
        placements.append((obj, x + dx / 2, y + dy / 2))
        x += dx + margin
        row_depth = max(row_depth, dy)

    for obj, x, y in placements:
        robot.grasp(obj)
        robot.place_at(x, y)
