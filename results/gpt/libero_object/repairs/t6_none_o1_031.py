def program(robot):
    foods = (
        "cereal bread toast oatmeal oats pancake pancakes waffle waffles egg eggs "
        "bacon yogurt bagel bagels croissant jam marmalade breakfast granola"
    ).split() + ["cream cheese"]
    drinks = ("milk", "orange juice", "apple juice", "coffee", "tea")
    objects = robot.objects()
    targets, butter = set(), set()
    has_food = False

    for obj in objects:
        if obj.category == "basket":
            continue
        name = " " + " ".join(obj.description.lower().replace("-", " ").split()) + " "
        label = (obj.category, obj.description)
        is_food = any(f" {food} " in name for food in foods)
        if is_food or any(f" {drink} " in name for drink in drinks):
            targets.add(label)
            has_food = has_food or is_food
        elif " butter " in name:
            butter.add(label)

    if has_food or not targets:
        targets.update(butter)

    for _ in range(4):
        basket = next(obj for obj in objects if obj.category == "basket")
        pending = [
            obj for obj in objects
            if (obj.category, obj.description) in targets
            and any(
                abs(center - middle) > width / 2
                for center, middle, width in zip(obj.pos, basket.pos, basket.size)
            )
        ]
        if not pending:
            return
        for obj in sorted(pending, key=lambda obj: obj.size[2], reverse=True):
            try:
                robot.grasp(obj)
            except PrimitiveError:
                continue
            robot.place_on(basket)
        objects = robot.objects()
