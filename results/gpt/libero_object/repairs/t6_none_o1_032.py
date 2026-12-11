def program(robot):
    objects = robot.objects()
    basket = next(obj for obj in objects if obj.category == "basket")
    foods = (
        "cereal bread toast oatmeal oats pancake pancakes waffle waffles egg eggs "
        "bacon yogurt bagel bagels croissant jam marmalade breakfast granola"
    ).split()
    drinks = ("milk", "orange juice", "apple juice", "coffee", "tea")
    targets, butter = [], []
    has_food = has_drink = False

    for obj in objects:
        if obj is basket:
            continue
        name = " " + " ".join(obj.description.lower().replace("-", " ").split()) + " "
        is_food = any(f" {food} " in name for food in foods)
        is_drink = any(f" {drink} " in name for drink in drinks)
        if is_food or is_drink or " cream cheese " in name:
            targets.append(obj)
            has_food = has_food or is_food
            has_drink = has_drink or is_drink
        elif " butter " in name:
            butter.append(obj)

    if has_food or not has_drink:
        targets.extend(butter)

    for obj in sorted(targets, key=lambda obj: obj.size[2], reverse=True):
        robot.grasp(obj)
        robot.place_on(basket)
