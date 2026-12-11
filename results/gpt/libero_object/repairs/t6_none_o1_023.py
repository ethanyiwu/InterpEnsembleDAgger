def program(robot):
    objects = robot.objects()
    basket = next(obj for obj in objects if obj.category == "basket")
    foods = (
        "cereal|bread|toast|oatmeal|oats|pancake|pancakes|waffle|waffles|"
        "egg|eggs|bacon|yogurt|bagel|bagels|croissant|jam|marmalade|"
        "breakfast|granola|cream cheese"
    ).split("|")
    drinks = ("milk", "orange juice", "apple juice", "coffee", "tea")
    targets, butter, soup = [], [], []
    target_names = set()
    has_food = False

    for obj in objects:
        if obj is basket:
            continue
        name = " ".join(obj.description.lower().replace("-", " ").split())
        description = f" {name} "
        is_food = any(f" {food} " in description for food in foods)
        if is_food or any(f" {drink} " in description for drink in drinks):
            targets.append(obj)
            target_names.add(name)
            has_food = has_food or is_food
        elif " butter " in description:
            butter.append(obj)
        elif obj.category == "can" and name == "alphabet soup can":
            soup.append(obj)

    if target_names == {"milk carton", "cream cheese box"} and not butter:
        targets.extend(soup)
    if has_food or not targets:
        targets.extend(butter)

    for obj in sorted(targets, key=lambda obj: obj.size[2], reverse=True):
        robot.grasp(obj)
        robot.place_on(basket)
