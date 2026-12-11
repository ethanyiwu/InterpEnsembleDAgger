def program(robot):
    breakfast = (
        "cereal", "milk", "orange juice", "apple juice", "coffee", "tea",
        "bread", "toast", "oatmeal", "oats", "pancake", "pancakes",
        "waffle", "waffles", "egg", "eggs", "bacon", "yogurt",
        "bagel", "bagels", "croissant", "butter", "jam", "marmalade",
        "breakfast", "granola", "cream cheese",
    )

    for attempt in range(3):
        objects = robot.objects()
        basket = next(obj for obj in objects if obj.category == "basket")
        bx, by, bz = basket.pos
        dx, dy, dz = basket.size
        floor, rim = bz - dz / 2, bz + dz / 2

        def needs_placing(obj):
            name = " " + obj.description.lower().replace("-", " ") + " "
            if obj.category == "basket" or not any(f" {food} " in name for food in breakfast):
                return False
            x, y, z = obj.pos
            return not (
                abs(x - bx) < dx / 2 and abs(y - by) < dy / 2
                and floor <= z <= max(rim, floor + obj.size[2] / 2 + 0.01)
            )

        pending = sorted(filter(needs_placing, objects),
                         key=lambda obj: obj.size[2], reverse=attempt != 1)
        if not pending:
            return
        for obj in pending:
            try:
                robot.grasp(obj)
            except PrimitiveError:
                continue
            robot.place_on(basket)
