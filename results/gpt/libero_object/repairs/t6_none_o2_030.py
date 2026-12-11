def program(robot):
    breakfast = (
        "cereal", "milk", "orange juice", "apple juice", "coffee", "tea",
        "bread", "toast", "oatmeal", "oats", "pancake", "pancakes",
        "waffle", "waffles", "egg", "eggs", "bacon", "yogurt",
        "bagel", "bagels", "croissant", "butter", "jam", "marmalade",
        "breakfast", "granola", "cream cheese",
    )

    def is_breakfast(obj):
        name = " " + obj.description.lower().replace("-", " ") + " "
        return obj.category != "basket" and any(f" {food} " in name for food in breakfast)

    objects = robot.objects()
    basket = next(obj for obj in objects if obj.category == "basket")
    items = sorted(filter(is_breakfast, objects), key=lambda obj: obj.size[2], reverse=True)
    for obj in items:
        robot.grasp(obj)
        robot.place_on(basket)

    tried = set()
    offsets = (0, -1, 1, -0.5, 0.5)
    for _ in range(2 * len(items)):
        objects = robot.objects()
        basket = next(obj for obj in objects if obj.category == "basket")
        rim = basket.pos[2] + basket.size[2] / 2

        for obj in filter(is_breakfast, objects):
            dx, dy = ((basket.size[i] - obj.size[i]) / 2 for i in (0, 1))
            bx, by, _ = basket.pos
            x, y, z = obj.pos
            if abs(x - bx) <= dx and abs(y - by) <= dy and z - obj.size[2] / 2 < rim - 0.003:
                continue
            if min(dx, dy) <= 0.002:
                continue

            for spot in ((bx + u * (dx - 0.002), by + v * (dy - 0.002))
                         for u in offsets for v in offsets):
                attempt = (obj.description, spot)
                if attempt in tried or any(
                    all(abs(spot[i] - other.pos[i]) < (obj.size[i] + other.size[i]) / 2 + 0.002
                        for i in (0, 1))
                    for other in objects if other is not basket and other is not obj
                ):
                    continue
                tried.add(attempt)
                try:
                    robot.grasp(obj)
                except PrimitiveError:
                    break
                robot.place_at(*spot)
                break
            else:
                continue
            break
        else:
            return
