def program(robot):
    breakfast = (
        "cereal", "milk", "orange juice", "apple juice", "coffee", "tea",
        "bread", "toast", "oatmeal", "oats", "pancake", "pancakes",
        "waffle", "waffles", "egg", "eggs", "bacon", "yogurt",
        "bagel", "bagels", "croissant", "butter", "jam", "marmalade",
        "breakfast", "granola", "cream cheese",
    )

    for retry in (False, True):
        objects = robot.objects()
        basket = next(obj for obj in objects if obj.category == "basket")
        rim = basket.pos[2] + basket.size[2] / 2

        for obj in sorted(objects, key=lambda obj: -obj.size[2]):
            description = " " + obj.description.lower().replace("-", " ") + " "
            if obj is basket or not any(f" {item} " in description for item in breakfast):
                continue
            if retry and obj.pos[2] - obj.size[2] / 2 < rim and all(
                abs(obj.pos[i] - basket.pos[i]) < basket.size[i] / 2
                for i in (0, 1)
            ):
                continue
            robot.grasp(obj)
            robot.place_on(basket)
