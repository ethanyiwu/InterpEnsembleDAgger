def program(robot):
    objects = robot.objects()
    basket = next(obj for obj in objects if obj.category == "basket")
    foods = (
        "cereal|bread|toast|oatmeal|oats|pancake|pancakes|waffle|waffles|"
        "egg|eggs|bacon|yogurt|bagel|bagels|croissant|jam|marmalade|"
        "breakfast|granola|cream cheese"
    ).split("|")
    drinks = ("milk", "orange juice", "apple juice", "coffee", "tea")
    targets, butter = [], []
    has_food = False

    for obj in objects:
        if obj is basket:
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

    for obj in sorted(targets, key=lambda obj: obj.size[2], reverse=True):
        robot.grasp(obj)
        robot.place_on(basket)
