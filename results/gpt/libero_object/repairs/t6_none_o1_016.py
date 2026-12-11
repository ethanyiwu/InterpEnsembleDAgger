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
            f" {food} " in description for food in breakfast
        )

    def inside(obj, basket):
        rim = basket.pos[2] + basket.size[2] / 2
        return (
            all(abs(obj.pos[i] - basket.pos[i]) < basket.size[i] / 2
                for i in (0, 1))
            and obj.pos[2] - obj.size[2] / 2 < rim
        )

    for attempt in range(6):
        objects = robot.objects()
        basket = next(obj for obj in objects if obj.category == "basket")
        foods = [obj for obj in objects if is_breakfast(obj)]
        outside = [obj for obj in foods if not inside(obj, basket)]
        if not outside:
            return

        batch = foods if attempt % 3 == 2 else outside
        for obj in sorted(batch, key=lambda obj: obj.size[2],
                          reverse=attempt % 2 == 0):
            try:
                robot.grasp(obj)
            except PrimitiveError:
                continue
            robot.place_on(basket)
