def program(robot):
    objects = robot.objects()
    basket = next(obj for obj in objects if obj.category == "basket")
    foods = (
        "cereal|milk|orange juice|apple juice|coffee|tea|bread|toast|oatmeal|"
        "oats|pancake|pancakes|waffle|waffles|egg|eggs|bacon|yogurt|bagel|"
        "bagels|croissant|butter|jam|marmalade|breakfast|granola|cream cheese"
    ).split("|")

    def breakfast(obj):
        name = " " + " ".join(obj.description.lower().replace("-", " ").split()) + " "
        return obj.category != "basket" and any(f" {food} " in name for food in foods)

    def inside(obj):
        return all(
            abs(position - center) <= width / 2
            for position, center, width in zip(obj.pos, basket.pos, basket.size)
        )

    for _ in range(3):
        pending = [obj for obj in objects if breakfast(obj) and not inside(obj)]
        if not pending:
            return
        for obj in sorted(pending, key=lambda obj: obj.size[2], reverse=True):
            robot.grasp(obj)
            robot.place_on(basket)
        objects = robot.objects()
