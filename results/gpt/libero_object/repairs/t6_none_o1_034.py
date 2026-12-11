def program(robot):
    foods = (
        "cereal bread toast oatmeal oats pancake pancakes waffle waffles egg eggs "
        "bacon yogurt bagel bagels croissant jam marmalade breakfast granola"
    ).split() + ["cream cheese"]
    drinks = ("milk", "orange juice", "apple juice", "coffee", "tea")
    targets, butter = set(), set()
    has_food = has_drink = False

    for obj in robot.objects():
        if obj.category == "basket":
            continue
        name = " " + " ".join(obj.description.lower().replace("-", " ").split()) + " "
        food = any(f" {word} " in name for word in foods)
        drink = any(f" {word} " in name for word in drinks)
        if food or drink:
            targets.add(obj.description)
            has_food = has_food or food
            has_drink = has_drink or drink
        elif " butter " in name:
            butter.add(obj.description)

    if has_food or not has_drink:
        targets.update(butter)

    for _ in range(3):
        objects = robot.objects()
        basket = next(obj for obj in objects if obj.category == "basket")
        bx, by, bz = basket.pos
        width, depth, height = basket.size
        pending = []
        for obj in objects:
            if obj is basket or obj.description not in targets:
                continue
            x, y, z = obj.pos
            if (abs(x - bx) < width / 2 and abs(y - by) < depth / 2
                    and z - obj.size[2] / 2 < bz + height / 2):
                continue
            pending.append(obj)
        if not pending:
            break
        for obj in sorted(pending, key=lambda obj: obj.size[2], reverse=True):
            try:
                robot.grasp(obj)
            except PrimitiveError:
                continue
            robot.place_on(basket)
