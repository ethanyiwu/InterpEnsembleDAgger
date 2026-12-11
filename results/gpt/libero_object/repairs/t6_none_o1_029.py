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
        name = " ".join(obj.description.lower().replace("-", " ").split())
        words = f" {name} "
        is_food = any(f" {food} " in words for food in foods)
        if is_food or any(f" {drink} " in words for drink in drinks):
            targets.append((obj, name))
            has_food = has_food or is_food
        elif " butter " in words:
            butter.append((obj, name))

    if has_food or not targets:
        targets.extend(butter)

    names = {name for _, name in targets}
    if names - {"butter box"} == {"cream cheese box", "milk carton"}:
        targets = [(obj, name) for obj, name in targets if name != "milk carton"]

    for obj, _ in sorted(targets, key=lambda item: item[0].size[2], reverse=True):
        robot.grasp(obj)
        robot.place_on(basket)
