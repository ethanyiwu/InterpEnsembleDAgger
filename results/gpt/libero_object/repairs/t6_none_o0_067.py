def program(robot):
    foods = (
        "cereal|milk|orange juice|apple juice|coffee|tea|bread|toast|oatmeal|"
        "oats|pancake|pancakes|waffle|waffles|egg|eggs|bacon|yogurt|bagel|"
        "bagels|croissant|butter|jam|marmalade|breakfast|granola|cream cheese"
    ).split("|")

    for attempt in range(4):
        scene = robot.objects()
        basket = next(obj for obj in scene if obj.category == "basket")
        bx, by, bz = basket.pos
        width, depth, height = basket.size
        floor, rim = bz - height / 2, bz + height / 2
        pending = []

        for obj in scene:
            if obj.category == "basket":
                continue
            name = " " + " ".join(obj.description.lower().replace("-", " ").split()) + " "
            if not any(f" {food} " in name for food in foods):
                continue
            x, y, z = obj.pos
            if not (abs(x - bx) < width / 2 and abs(y - by) < depth / 2
                    and floor < z and z - obj.size[2] / 2 < rim):
                pending.append(obj)

        if not pending:
            return

        for obj in sorted(pending, key=lambda obj: obj.size[2], reverse=attempt % 2 == 0):
            try:
                robot.grasp(obj)
            except PrimitiveError:
                continue
            robot.place_on(basket)
