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

    def over(pos, obj):
        return all(abs(pos[i] - obj.pos[i]) <= obj.size[i] / 2 for i in (0, 1))

    def load(items, tallest_first):
        for obj in sorted(items, key=lambda obj: obj.size[2], reverse=tallest_first):
            robot.grasp(obj)
            robot.place_on(basket)

    scene = robot.objects()
    basket = next(obj for obj in scene if obj.category == "basket")
    items = list(filter(is_breakfast, scene))
    starts = [obj.pos[:2] for obj in items if not over(obj.pos, basket)]
    load(items, tallest_first=True)

    scene = robot.objects()
    items = list(filter(is_breakfast, scene))
    rim = basket.pos[2] + basket.size[2] / 2
    above_basket = [obj for obj in items if over(obj.pos, basket)]
    missing = [
        obj for obj in items
        if not over(obj.pos, basket)
        or obj.pos[2] >= rim + max(0, obj.size[2] - basket.size[2]) / 2
    ]
    if missing:
        free = [pos for pos in starts if not any(over(pos, obj) for obj in scene)]
        if len(free) >= len(above_basket):
            top_first = sorted(above_basket, key=lambda obj: obj.pos[2], reverse=True)
            for obj, (x, y) in zip(top_first, free):
                robot.grasp(obj)
                robot.place_at(x, y)
            load(filter(is_breakfast, robot.objects()), tallest_first=False)
        else:
            load(missing, tallest_first=True)
