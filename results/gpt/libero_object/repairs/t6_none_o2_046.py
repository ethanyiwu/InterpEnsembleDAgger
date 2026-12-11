def program(robot):
    breakfast = (
        "cereal", "milk", "orange juice", "apple juice", "coffee", "tea",
        "bread", "toast", "oatmeal", "oats", "pancake", "pancakes",
        "waffle", "waffles", "egg", "eggs", "bacon", "yogurt",
        "bagel", "bagels", "croissant", "butter", "jam", "marmalade",
        "breakfast", "granola", "cream cheese",
    )

    def scene():
        objects = robot.objects()
        basket = next(obj for obj in objects if obj.category == "basket")
        items = [
            obj for obj in objects if obj.category != "basket" and any(
                f" {food} " in " " + obj.description.lower().replace("-", " ") + " "
                for food in breakfast
            )
        ]
        return basket, items

    def inside(obj, basket):
        return all(abs(obj.pos[i] - basket.pos[i]) <= basket.size[i] / 2
                   for i in range(3))

    def grasp(obj):
        try:
            robot.grasp(obj)
        except PrimitiveError:
            return False
        return True

    basket, items = scene()
    slots = [obj.pos[:2] for obj in items if not inside(obj, basket)]

    for attempt in range(4):
        basket, items = scene()
        pending = [obj for obj in items if not inside(obj, basket)]
        if not pending:
            return

        if attempt == 2:
            for obj in sorted(items, key=lambda obj: obj.pos[2], reverse=True):
                if not inside(obj, basket):
                    continue
                objects = robot.objects()
                for slot in slots:
                    if all(any(abs(slot[i] - other.pos[i]) >=
                               (obj.size[i] + other.size[i]) / 2
                               for i in (0, 1)) for other in objects):
                        if grasp(obj):
                            robot.place_at(*slot)
                        break
            basket, items = scene()
            pending = [obj for obj in items if not inside(obj, basket)]

        for obj in sorted(pending, key=lambda obj: obj.size[2], reverse=attempt < 2):
            if grasp(obj):
                robot.place_on(basket)

    basket, items = scene()
    if any(not inside(obj, basket) for obj in items):
        raise RuntimeError("Some breakfast items did not settle inside the basket")
