def program(robot):
    foods = (
        "cereal|milk|orange juice|apple juice|coffee|tea|bread|toast|oatmeal|"
        "oats|pancake|pancakes|waffle|waffles|egg|eggs|bacon|yogurt|bagel|"
        "bagels|croissant|butter|jam|marmalade|breakfast|granola|cream cheese|"
        "chocolate pudding"
    ).split("|")

    scene = robot.objects()
    basket = next(obj for obj in scene if obj.category == "basket")

    for obj in sorted(scene, key=lambda obj: obj.size[2], reverse=True):
        if obj.category == "basket":
            continue
        name = " " + " ".join(obj.description.lower().replace("-", " ").split()) + " "
        if any(f" {food} " in name for food in foods):
            robot.grasp(obj)
            robot.place_on(basket)
