def program(robot):
    breakfast = (
        "cereal", "milk", "orange juice", "apple juice", "coffee", "tea",
        "bread", "toast", "oatmeal", "oats", "pancake", "pancakes",
        "waffle", "waffles", "egg", "eggs", "bacon", "yogurt",
        "bagel", "bagels", "croissant", "butter", "jam", "marmalade",
        "breakfast", "granola", "cream cheese",
    )

    def wanted(obj):
        description = " " + obj.description.lower().replace("-", " ") + " "
        return obj.category != "basket" and any(
            f" {name} " in description for name in breakfast
        )

    objects = robot.objects()
    basket = next(obj for obj in objects if obj.category == "basket")
    for obj in filter(wanted, objects):
        robot.grasp(obj)
        robot.place_on(basket)

    objects = robot.objects()
    basket = next(obj for obj in objects if obj.category == "basket")
    items = list(filter(wanted, objects))
    bx, by, bz = basket.pos
    width, depth, height = basket.size

    def inside(obj):
        x, y, z = obj.pos
        return (abs(x - bx) < width / 2 and abs(y - by) < depth / 2
                and z - obj.size[2] / 2 < bz + height / 2)

    if all(map(inside, items)):
        return

    gap = 0.009
    left = bx - width / 2 + gap
    x, y, row_depth = left, by - depth / 2 + gap, 0
    slots = []
    for obj in sorted(items, key=lambda obj: obj.size[1], reverse=True):
        dx, dy, _ = obj.size
        if x + dx > bx + width / 2 - gap:
            x, y, row_depth = left, y + row_depth + gap, 0
        if x + dx > bx + width / 2 - gap or y + dy > by + depth / 2 - gap:
            return
        slots.append((obj, x + dx / 2, y + dy / 2))
        x += dx + gap
        row_depth = max(row_depth, dy)

    for obj, x, y in sorted(slots, key=lambda slot: not inside(slot[0])):
        robot.grasp(obj)
        robot.place_at(x, y)
