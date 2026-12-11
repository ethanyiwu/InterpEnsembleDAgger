def program(robot):
    breakfast = (
        "cereal", "milk", "orange juice", "apple juice", "coffee", "tea",
        "bread", "toast", "oatmeal", "oats", "pancake", "pancakes",
        "waffle", "waffles", "egg", "eggs", "bacon", "yogurt",
        "bagel", "bagels", "croissant", "butter", "jam", "marmalade",
        "breakfast", "granola", "cream cheese",
    )

    def is_breakfast(obj):
        description = f" {obj.description.lower().replace('-', ' ')} "
        return obj.category != "basket" and any(
            f" {food} " in description for food in breakfast
        )

    def in_basket(obj, basket):
        x, y, z = obj.pos
        bx, by, bz = basket.pos
        dx, dy, dz = basket.size
        return (
            abs(x - bx) <= dx / 2
            and abs(y - by) <= dy / 2
            and bz - dz / 2 <= z
            and z - obj.size[2] / 2 < bz + dz / 2
        )

    for attempt in range(4):
        objects = robot.objects()
        basket = next(obj for obj in objects if obj.category == "basket")
        items = [obj for obj in objects if is_breakfast(obj)]
        missing = [obj for obj in items if not in_basket(obj, basket)]
        if not missing:
            return
        targets = items if attempt == 2 else missing
        for obj in sorted(targets, key=lambda obj: obj.size[2], reverse=attempt != 2):
            try:
                robot.grasp(obj)
            except PrimitiveError:
                continue
            robot.place_on(basket)
