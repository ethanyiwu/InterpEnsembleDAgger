def program(robot):
    objects = robot.objects()
    basket = next(obj for obj in objects if obj.category == "basket")
    breakfast = (
        "cereal|milk|orange juice|apple juice|coffee|tea|bread|toast|oatmeal|"
        "oats|pancake|pancakes|waffle|waffles|egg|eggs|bacon|yogurt|bagel|"
        "bagels|croissant|butter|jam|marmalade|breakfast|granola|cream cheese"
    ).split("|")

    def is_breakfast(obj):
        words = obj.description.lower().replace("-", " ").split()
        description = " " + " ".join(words) + " "
        return obj.category != "basket" and any(
            f" {item} " in description for item in breakfast
        )

    for obj in sorted(filter(is_breakfast, objects), key=lambda obj: -obj.size[2]):
        robot.grasp(obj)
        robot.place_on(basket)
