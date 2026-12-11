def program(robot):
    breakfast = (
        "cereal", "milk", "orange juice", "apple juice", "coffee", "tea",
        "bread", "toast", "oatmeal", "oats", "pancake", "pancakes",
        "waffle", "waffles", "egg", "eggs", "bacon", "yogurt",
        "bagel", "bagels", "croissant", "butter", "jam", "marmalade",
        "breakfast", "granola", "cream cheese",
    )

    def needs_placing(obj, basket):
        description = " " + obj.description.lower().replace("-", " ") + " "
        if obj.category == "basket" or not any(
            f" {item} " in description for item in breakfast
        ):
            return False
        x, y, z = obj.pos
        bx, by, bz = basket.pos
        dx, dy, dz = basket.size
        return not (
            abs(x - bx) <= dx / 2
            and abs(y - by) <= dy / 2
            and z >= bz - dz / 2
            and z - obj.size[2] / 2 <= bz + dz / 2 + 0.005
        )

    for _ in range(3):
        objects = robot.objects()
        basket = next(obj for obj in objects if obj.category == "basket")
        items = [obj for obj in objects if needs_placing(obj, basket)]
        if not items:
            return
        for obj in sorted(items, key=lambda obj: obj.size[2], reverse=True):
            try:
                robot.grasp(obj)
            except PrimitiveError:
                continue
            robot.place_on(basket)
