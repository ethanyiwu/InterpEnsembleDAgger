def program(robot):
    foods = (
        "cereal|milk|orange juice|apple juice|coffee|tea|bread|toast|oatmeal|"
        "oats|pancake|pancakes|waffle|waffles|egg|eggs|bacon|yogurt|bagel|"
        "bagels|croissant|butter|jam|marmalade|breakfast|granola|cream cheese"
    ).split("|")

    def breakfast(obj):
        name = " ".join(obj.description.lower().replace("-", " ").split())
        return obj.category != "basket" and any(f" {food} " in f" {name} " for food in foods)

    def in_basket(obj, basket):
        bottom = obj.pos[2] - obj.size[2] / 2
        rim = basket.pos[2] + basket.size[2] / 2
        return bottom <= rim and all(
            abs(obj.pos[i] - basket.pos[i]) < basket.size[i] / 2 for i in (0, 1)
        )

    for attempt in range(5):
        objects = robot.objects()
        basket = next(obj for obj in objects if obj.category == "basket")
        pending = [obj for obj in objects if breakfast(obj) and not in_basket(obj, basket)]
        if not pending:
            return
        if attempt == 4:
            raise RuntimeError("Breakfast items are still outside the basket")
        for obj in sorted(pending, key=lambda obj: obj.size[2], reverse=attempt % 2 == 0):
            try:
                robot.grasp(obj)
            except PrimitiveError:
                continue
            robot.place_on(basket)
