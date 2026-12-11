def program(robot):
    objects = robot.objects()
    basket = next(obj for obj in objects if obj.category == "basket")
    foods = (
        "cereal|milk|orange juice|apple juice|coffee|tea|bread|toast|oatmeal|"
        "oats|pancake|pancakes|waffle|waffles|egg|eggs|bacon|yogurt|bagel|"
        "bagels|croissant|butter|jam|marmalade|breakfast|granola|cream cheese|"
        "chocolate pudding"
    ).split("|")

    def breakfast(obj):
        name = " ".join(obj.description.lower().replace("-", " ").split())
        return obj.category != "basket" and any(
            f" {food} " in f" {name} " for food in foods
        )

    for obj in sorted(filter(breakfast, objects), key=lambda obj: obj.size[2], reverse=True):
        robot.grasp(obj)
        robot.place_on(basket)
