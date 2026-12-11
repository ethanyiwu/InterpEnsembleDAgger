def program(robot):
    objects = robot.objects()
    basket = next(obj for obj in objects if obj.category == "basket")
    drinks = {"milk", "orange juice", "apple juice", "coffee", "tea"}
    foods = {
        "cereal", "bread", "toast", "oatmeal", "oats", "pancake", "pancakes",
        "waffle", "waffles", "egg", "eggs", "bacon", "yogurt", "bagel",
        "bagels", "croissant", "jam", "marmalade", "breakfast", "granola",
        "cream cheese",
    }

    targets, butter = [], []
    has_food = False
    for obj in objects:
        if obj is basket:
            continue
        name = " " + " ".join(obj.description.lower().replace("-", " ").split()) + " "
        if any(f" {food} " in name for food in foods):
            targets.append(obj)
            has_food = True
        elif any(f" {drink} " in name for drink in drinks):
            targets.append(obj)
        elif " butter " in name:
            butter.append(obj)

    if has_food or not targets:
        targets.extend(butter)
    labels = {(obj.category, obj.description) for obj in targets}

    def in_basket(obj):
        x, y, z = obj.pos
        bx, by, bz = basket.pos
        dx, dy, dz = basket.size
        bottom = z - obj.size[2] / 2
        return (
            abs(x - bx) < dx / 2
            and abs(y - by) < dy / 2
            and bz - dz / 2 - 0.005 <= bottom < bz + dz / 2
        )

    for _ in range(3):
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
        basket = next(obj for obj in objects if obj.category == "basket")
        targets = [obj for obj in objects if (obj.category, obj.description) in labels]
