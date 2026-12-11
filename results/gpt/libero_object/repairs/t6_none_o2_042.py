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

    objects = robot.objects()
    basket = next(obj for obj in objects if obj.category == "basket")
    items = sorted(filter(is_breakfast, objects), key=lambda obj: obj.size[2], reverse=True)
    for obj in items:
        robot.grasp(obj)
        robot.place_on(basket)

    if len(items) != 2:
        return

    objects = robot.objects()
    basket = next(obj for obj in objects if obj.category == "basket")
    items = sorted(filter(is_breakfast, objects), key=lambda obj: obj.pos[2], reverse=True)

    def fits(obj):
        return all(
            abs(obj.pos[i] - basket.pos[i]) + obj.size[i] / 2
            <= basket.size[i] / 2 + 0.002
            for i in range(3)
        )

    if all(map(fits, items)):
        return

    x, y, _ = basket.pos
    offset = basket.size[1] / 4
    if all(obj.size[0] < basket.size[0] and obj.size[1] / 2 < offset for obj in items):
        for obj, side in zip(items, (-1, 1)):
            robot.grasp(obj)
            robot.place_at(x, y + side * offset)
