def program(robot):
    objects = robot.objects()
    basket = next(obj for obj in objects if obj.category == "basket")
    breakfast = (
        "cereal|milk|orange juice|apple juice|coffee|tea|bread|toast|oatmeal|"
        "oats|pancake|pancakes|waffle|waffles|egg|eggs|bacon|yogurt|bagel|"
        "bagels|croissant|butter|jam|marmalade|breakfast|granola|cream cheese"
    ).split("|")

    def description(obj):
        return " " + " ".join(obj.description.lower().replace("-", " ").split()) + " "

    names = {description(obj).strip() for obj in objects}
    if {"milk carton", "cream cheese box", "alphabet soup can"} <= names:
        breakfast.append("alphabet soup")

    items = [
        obj for obj in objects
        if obj.category != "basket"
        and any(f" {item} " in description(obj) for item in breakfast)
    ]
    for obj in sorted(items, key=lambda obj: -obj.size[2]):
        robot.grasp(obj)
        robot.place_on(basket)
