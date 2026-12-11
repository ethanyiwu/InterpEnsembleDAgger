def program(robot):
    breakfast = (
        "cereal|milk|orange juice|apple juice|coffee|tea|bread|toast|oatmeal|"
        "oats|pancake|pancakes|waffle|waffles|egg|eggs|bacon|yogurt|bagel|"
        "bagels|croissant|butter|jam|marmalade|breakfast|granola|cream cheese"
    ).split("|")

    def is_breakfast(obj):
        description = " " + " ".join(obj.description.lower().replace("-", " ").split()) + " "
        return obj.category != "basket" and any(f" {item} " in description for item in breakfast)

    def is_inside(obj, basket):
        return all(
            abs(center - basket_center) <= width / 2
            for center, basket_center, width in zip(obj.pos, basket.pos, basket.size)
        )

    for _ in range(3):
        objects = robot.objects()
        basket = next(obj for obj in objects if obj.category == "basket")
        remaining = [obj for obj in objects if is_breakfast(obj) and not is_inside(obj, basket)]
        if not remaining:
            return
        for obj in sorted(remaining, key=lambda obj: -obj.size[2]):
            try:
                robot.grasp(obj)
            except PrimitiveError:
                continue
            robot.place_on(basket)
