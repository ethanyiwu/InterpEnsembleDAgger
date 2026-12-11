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

    def in_basket(obj, basket):
        x, y, z = obj.pos
        bx, by, bz = basket.pos
        dx, dy, dz = basket.size
        return (
            abs(x - bx) < dx / 2
            and abs(y - by) < dy / 2
            and z > bz - dz / 2
            and z - obj.size[2] / 2 < bz + dz / 2
        )

    for attempt in range(8):
        objects = robot.objects()
        basket = next((obj for obj in objects if obj.category == "basket"), None)
        if basket is None:
            return
        pending = [obj for obj in objects if is_breakfast(obj) and not in_basket(obj, basket)]
        if not pending:
            return
        pending.sort(key=lambda obj: obj.size[2], reverse=attempt % 2 == 0)
        for obj in pending:
            try:
                robot.grasp(obj)
            except PrimitiveError:
                continue
            robot.place_on(basket)
