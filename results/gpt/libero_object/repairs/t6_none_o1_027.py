def program(robot):
    objects = robot.objects()
    basket = next(obj for obj in objects if obj.category == "basket")
    foods = (
        "cereal|bread|toast|oatmeal|oats|pancake|pancakes|waffle|waffles|"
        "egg|eggs|bacon|yogurt|bagel|bagels|croissant|jam|marmalade|"
        "breakfast|granola|cream cheese"
    ).split("|")
    drinks = ("milk", "orange juice", "apple juice", "coffee", "tea")

    def in_basket(obj):
        x, y, z = obj.pos
        bx, by, bz = basket.pos
        width, depth, height = basket.size
        return (
            abs(x - bx) < width / 2
            and abs(y - by) < depth / 2
            and z - obj.size[2] / 2 < bz + height / 2 - 0.005
        )

    for _ in range(4):
        targets, butter = [], []
        has_food = False
        for obj in objects:
            if obj.category == "basket":
                continue
            name = " " + " ".join(obj.description.lower().replace("-", " ").split()) + " "
            is_food = any(f" {food} " in name for food in foods)
            if is_food or any(f" {drink} " in name for drink in drinks):
                targets.append(obj)
                has_food = has_food or is_food
            elif " butter " in name:
                butter.append(obj)

        if has_food or not targets:
            targets.extend(butter)
        pending = [obj for obj in targets if not in_basket(obj)]
        if not pending:
            return

        for obj in sorted(pending, key=lambda obj: obj.size[2], reverse=True):
            try:
                robot.grasp(obj)
            except PrimitiveError:
                continue
            robot.place_on(basket)

        objects = robot.objects()
