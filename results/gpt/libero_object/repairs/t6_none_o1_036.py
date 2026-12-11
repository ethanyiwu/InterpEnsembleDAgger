def program(robot):
    objects = robot.objects()
    basket = next(obj for obj in objects if obj.category == "basket")
    foods = set((
        "cereal bread toast oatmeal oats pancake pancakes waffle waffles egg eggs "
        "bacon yogurt bagel bagels croissant jam marmalade breakfast granola"
    ).split())
    drinks = ("milk", "orange juice", "apple juice", "coffee", "tea")
    targets, spreads = [], []
    has_food = has_drink = False

    for obj in objects:
        if obj is basket:
            continue
        words = obj.description.lower().replace("-", " ").split()
        name = " " + " ".join(words) + " "
        is_food = bool(foods.intersection(words))
        is_drink = any(f" {drink} " in name for drink in drinks)
        if is_food or is_drink:
            targets.append(obj)
            has_food |= is_food
            has_drink |= is_drink
        elif "butter" in words or " cream cheese " in name:
            spreads.append(obj)

    if has_food or not has_drink:
        targets.extend(spreads)

    for obj in sorted(targets, key=lambda obj: obj.size[2], reverse=True):
        robot.grasp(obj)
        robot.place_on(basket)
