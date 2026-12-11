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
        bx, by, bz = basket.pos
        dx, dy, dz = basket.size
        pending = []

        for obj in objects:
            description = " " + obj.description.lower().replace("-", " ") + " "
            if obj is basket or not any(f" {item} " in description for item in breakfast):
                continue
            x, y, z = obj.pos
            inside = (
                abs(x - bx) < dx / 2
                and abs(y - by) < dy / 2
                and z - obj.size[2] / 2 < bz + dz / 2
            )
            if not inside:
                pending.append(obj)

        if not pending:
            return

        for obj in sorted(pending, key=lambda obj: obj.size[2], reverse=True):
            try:
                robot.grasp(obj)
            except PrimitiveError:
                continue
            robot.place_on(basket)
