def program(robot):
    foods = (
        "cereal|milk|orange juice|apple juice|coffee|tea|bread|toast|oatmeal|"
        "oats|pancake|pancakes|waffle|waffles|egg|eggs|bacon|yogurt|bagel|"
        "bagels|croissant|butter|jam|marmalade|breakfast|granola|cream cheese"
    ).split("|")

    scene = robot.objects()
    basket = next(obj for obj in scene if obj.category == "basket")
    bx, by, bz = basket.pos
    dx, dy, dz = basket.size

    for _ in range(5):
        pending = []
        for obj in scene:
            if obj.category == "basket":
                continue
            name = " " + " ".join(obj.description.lower().replace("-", " ").split()) + " "
            if not any(f" {food} " in name for food in foods):
                continue
            x, y, z = obj.pos
            if not (abs(x - bx) < dx / 2 and abs(y - by) < dy / 2
                    and bz - dz / 2 < z < bz + (dz + obj.size[2]) / 2):
                pending.append(obj)

        if not pending:
            return

        for obj in sorted(pending, key=lambda obj: obj.size[2], reverse=True):
            try:
                robot.grasp(obj)
            except PrimitiveError:
                continue
            robot.place_on(basket)

        scene = robot.objects()
