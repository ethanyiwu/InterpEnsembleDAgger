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

    targets = []
    butter_boxes = []
    has_food = False
    for obj in objects:
        if obj is basket:
            continue
        description = " " + " ".join(obj.description.lower().replace("-", " ").split()) + " "
        if any(f" {food} " in description for food in foods):
            targets.append(obj)
            has_food = True
        elif any(f" {drink} " in description for drink in drinks):
            targets.append(obj)
        elif " butter " in description:
            butter_boxes.append(obj)

    if has_food or not targets:
        targets.extend(butter_boxes)

    for obj in sorted(targets, key=lambda obj: obj.size[2], reverse=True):
        robot.grasp(obj)
        robot.place_on(basket)
