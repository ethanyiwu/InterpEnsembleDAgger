def program(robot):
    breakfast = (
        "cereal", "milk", "orange juice", "apple juice", "coffee", "tea",
        "bread", "toast", "oatmeal", "oats", "pancake", "pancakes",
        "waffle", "waffles", "egg", "eggs", "bacon", "yogurt",
        "bagel", "bagels", "croissant", "butter", "jam", "marmalade",
        "breakfast", "granola", "cream cheese",
    )

    for attempt in range(4):
        objects = robot.objects()
        basket = next(obj for obj in objects if obj.category == "basket")
        rim = basket.pos[2] + basket.size[2] / 2
        pending = []
        for obj in objects:
            if obj.category == "basket":
                continue
            description = " " + obj.description.lower().replace("-", " ") + " "
            if any(f" {item} " in description for item in breakfast):
                inside = all(
                    abs(obj.pos[i] - basket.pos[i]) < basket.size[i] / 2
                    for i in (0, 1)
                ) and obj.pos[2] - obj.size[2] / 2 < rim
                if not inside:
                    pending.append(obj)
        if not pending:
            return

        for obj in sorted(pending, key=lambda obj: obj.size[2],
                          reverse=attempt % 2 == 0):
            try:
                robot.grasp(obj)
            except PrimitiveError:
                continue
            robot.place_on(basket)
