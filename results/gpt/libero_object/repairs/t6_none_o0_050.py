def program(robot):
    foods = (
        "cereal|milk|orange juice|apple juice|coffee|tea|bread|toast|oatmeal|"
        "oats|pancake|pancakes|waffle|waffles|egg|eggs|bacon|yogurt|bagel|"
        "bagels|croissant|butter|jam|marmalade|breakfast|granola|cream cheese"
    ).split("|")

    def breakfast(obj):
        name = " " + " ".join(obj.description.lower().replace("-", " ").split()) + " "
        return obj.category != "basket" and any(f" {food} " in name for food in foods)

    for attempt in range(3):
        objects = robot.objects()
        basket = next(obj for obj in objects if obj.category == "basket")

        def inside(obj):
            return all(
                abs(center - target) < width / 2
                for center, target, width in zip(obj.pos, basket.pos, basket.size)
            )

        pending = [
            obj for obj in objects if breakfast(obj) and (attempt == 0 or not inside(obj))
        ]
        if not pending:
            break
        for obj in sorted(pending, key=lambda obj: obj.size[2], reverse=True):
            try:
                robot.grasp(obj)
            except PrimitiveError:
                continue
            robot.place_on(basket)
