def program(robot):
    breakfast = (
        "cereal", "milk", "orange juice", "apple juice", "coffee", "tea",
        "bread", "toast", "oatmeal", "oats", "pancake", "pancakes",
        "waffle", "waffles", "egg", "eggs", "bacon", "yogurt",
        "bagel", "bagels", "croissant", "butter", "jam", "marmalade",
        "breakfast", "granola", "cream cheese",
    )

    for _ in range(3):
        objects = robot.objects()
        basket = next(obj for obj in objects if obj.category == "basket")
        bx, by, _ = basket.pos
        width, depth, _ = basket.size
        pending = []

        for obj in objects:
            x, y, _ = obj.pos
            if obj is basket or (abs(x - bx) < width / 2 and abs(y - by) < depth / 2):
                continue
            description = " " + obj.description.lower().replace("-", " ") + " "
            if any(f" {item} " in description for item in breakfast):
                pending.append(obj)

        if not pending:
            return

        for obj in sorted(pending, key=lambda obj: obj.size[2], reverse=True):
            try:
                robot.grasp(obj)
            except PrimitiveError:
                continue
            robot.place_on(basket)
