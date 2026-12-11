def program(robot):
    breakfast = (
        "cereal", "milk", "orange juice", "apple juice", "coffee", "tea",
        "bread", "toast", "oatmeal", "oats", "pancake", "pancakes",
        "waffle", "waffles", "egg", "eggs", "bacon", "yogurt",
        "bagel", "bagels", "croissant", "butter", "jam", "marmalade",
        "breakfast", "granola", "cream cheese",
    )

    def in_basket(obj, basket):
        x, y, z = obj.pos
        bx, by, bz = basket.pos
        width, depth, height = basket.size
        return (
            abs(x - bx) < width / 2
            and abs(y - by) < depth / 2
            and z > bz - height / 2
            and z - obj.size[2] / 2 < bz + height / 2
        )

    for attempt in range(4):
        objects = robot.objects()
        basket = next(obj for obj in objects if obj.category == "basket")
        pending = []
        for obj in objects:
            if obj.category == "basket" or in_basket(obj, basket):
                continue
            description = " " + obj.description.lower().replace("-", " ") + " "
            if any(f" {item} " in description for item in breakfast):
                pending.append(obj)

        if not pending:
            return
        for obj in sorted(pending, key=lambda obj: obj.size[2], reverse=attempt % 2 == 0):
            try:
                robot.grasp(obj)
            except PrimitiveError:
                continue
            robot.place_on(basket)
