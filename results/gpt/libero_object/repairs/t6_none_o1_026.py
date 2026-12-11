def program(robot):
    foods = (
        "cereal|bread|toast|oatmeal|oats|pancake|pancakes|waffle|waffles|"
        "egg|eggs|bacon|yogurt|bagel|bagels|croissant|jam|marmalade|"
        "breakfast|granola|cream cheese"
    ).split("|")
    drinks = ("milk", "orange juice", "apple juice", "coffee", "tea")

    for attempt in range(4):
        objects = robot.objects()
        basket = next(obj for obj in objects if obj.category == "basket")
        meals, beverages, butter = [], [], []

        for obj in objects:
            if obj.category == "basket":
                continue
            name = " " + " ".join(obj.description.lower().replace("-", " ").split()) + " "
            if any(f" {food} " in name for food in foods):
                meals.append(obj)
            elif any(f" {drink} " in name for drink in drinks):
                beverages.append(obj)
            elif " butter " in name:
                butter.append(obj)

        def in_basket(obj):
            bottom = obj.pos[2] - obj.size[2] / 2
            return (
                all(abs(obj.pos[i] - basket.pos[i]) < basket.size[i] / 2 for i in (0, 1))
                and abs(bottom - basket.pos[2]) <= basket.size[2] / 2 + 0.005
            )

        targets = meals + beverages
        if meals or not targets:
            targets += butter
        pending = [obj for obj in targets if not in_basket(obj)]
        if not pending:
            return

        pending.sort(key=lambda obj: obj.size[2], reverse=attempt % 2 == 0)
        for obj in pending:
            try:
                robot.grasp(obj)
            except PrimitiveError:
                continue
            robot.place_on(basket)
