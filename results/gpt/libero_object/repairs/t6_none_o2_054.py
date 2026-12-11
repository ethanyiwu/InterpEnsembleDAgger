def program(robot):
    breakfast = (
        "cereal", "milk", "orange juice", "apple juice", "coffee", "tea",
        "bread", "toast", "oatmeal", "oats", "pancake", "pancakes",
        "waffle", "waffles", "egg", "eggs", "bacon", "yogurt",
        "bagel", "bagels", "croissant", "butter", "jam", "marmalade",
        "breakfast", "granola", "cream cheese",
    )

    objects = robot.objects()
    basket = next(obj for obj in objects if obj.category == "basket")
    bx, by, bz = basket.pos
    width, depth, height = basket.size
    rim = bz + height / 2

    def needs_placing(obj):
        description = " " + obj.description.lower().replace("-", " ") + " "
        if obj.category == "basket" or not any(
            f" {food} " in description for food in breakfast
        ):
            return False
        x, y, z = obj.pos
        return not (
            abs(x - bx) < width / 2
            and abs(y - by) < depth / 2
            and bz - height / 2 <= z
            and z - obj.size[2] / 2 < rim
        )

    for _ in range(3):
        items = sorted(filter(needs_placing, objects),
                       key=lambda obj: obj.size[2], reverse=True)
        if not items:
            return
        for obj in items:
            try:
                robot.grasp(obj)
            except PrimitiveError:
                continue
            robot.place_on(basket)
        objects = robot.objects()
