def program(robot):
    basket = next(obj for obj in robot.objects() if obj.category == "basket")
    breakfast = (
        "cereal", "milk", "orange juice", "apple juice", "coffee", "tea",
        "bread", "toast", "oatmeal", "oats", "pancake", "pancakes",
        "waffle", "waffles", "egg", "eggs", "bacon", "yogurt",
        "bagel", "bagels", "croissant", "butter", "jam", "marmalade",
        "breakfast", "granola", "cream cheese"
    )

    def is_breakfast(obj):
        words = " " + obj.description.lower().replace("-", " ") + " "
        return obj.category != "basket" and any(f" {item} " in words for item in breakfast)

    def inside(obj):
        x, y, z = obj.pos
        bx, by, bz = basket.pos
        dx, dy, dz = basket.size
        bottom = z - obj.size[2] / 2
        return (abs(x - bx) < dx / 2 and abs(y - by) < dy / 2
                and bz - dz / 2 - 0.005 <= bottom < bz + dz / 2 - 0.003)

    def free_position(obj, contents):
        bx, by, _ = basket.pos
        dx, dy, _ = obj.size
        rx = (basket.size[0] - dx) / 2 - 0.003
        ry = (basket.size[1] - dy) / 2 - 0.003
        if rx < 0 or ry < 0:
            return None
        for u in (-1, 1, -0.5, 0.5, 0):
            for v in (-1, 1, -0.5, 0.5, 0):
                x, y = bx + u * rx, by + v * ry
                if all(abs(x - other.pos[0]) >= (dx + other.size[0]) / 2
                       or abs(y - other.pos[1]) >= (dy + other.size[1]) / 2
                       for other in contents):
                    return x, y

    for attempt in range(5):
        items = [obj for obj in robot.objects() if is_breakfast(obj)]
        pending = [obj for obj in items if not inside(obj)]
        if not pending:
            return
        if attempt:
            pending.sort(key=lambda obj: obj.size[0] * obj.size[1], reverse=True)
        for obj in pending:
            if inside(obj):
                continue
            point = None
            if attempt in (2, 3):
                point = free_position(obj, [
                    other for other in robot.objects()
                    if other.category != "basket" and inside(other)
                ])
            try:
                robot.grasp(obj)
            except PrimitiveError:
                continue
            if point is None:
                robot.place_on(basket)
            else:
                robot.place_at(*point)

    if any(is_breakfast(obj) and not inside(obj) for obj in robot.objects()):
        raise RuntimeError("Some breakfast items are still outside the basket")
