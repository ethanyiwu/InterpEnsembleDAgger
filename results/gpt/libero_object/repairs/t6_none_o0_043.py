def program(robot):
    foods = (
        "cereal|milk|orange juice|apple juice|coffee|tea|bread|toast|oatmeal|"
        "oats|pancake|pancakes|waffle|waffles|egg|eggs|bacon|yogurt|bagel|"
        "bagels|croissant|butter|jam|marmalade|breakfast|granola|cream cheese"
    ).split("|")

    for _ in range(4):
        objects = robot.objects()
        basket = next(obj for obj in objects if obj.category == "basket")
        bx, by, bz = basket.pos
        bw, bd, bh = basket.size
        pending = []

        for obj in objects:
            name = " ".join(obj.description.lower().replace("-", " ").split())
            if obj.category == "basket" or not any(
                f" {food} " in f" {name} " for food in foods
            ):
                continue
            x, y, z = obj.pos
            bottom = z - obj.size[2] / 2
            if not (
                abs(x - bx) < bw / 2
                and abs(y - by) < bd / 2
                and bottom < bz + bh / 2
            ):
                pending.append(obj)

        if not pending:
            return
        for obj in sorted(pending, key=lambda obj: -obj.size[2]):
            try:
                robot.grasp(obj)
            except PrimitiveError:
                continue
            robot.place_on(basket)
