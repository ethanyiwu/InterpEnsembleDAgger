def program(robot):
    foods = (
        "cereal|milk|orange juice|apple juice|coffee|tea|bread|toast|oatmeal|"
        "oats|pancake|pancakes|waffle|waffles|egg|eggs|bacon|yogurt|bagel|"
        "bagels|croissant|butter|jam|marmalade|breakfast|granola|cream cheese"
    ).split("|")

    def breakfast(obj):
        name = " ".join(obj.description.lower().replace("-", " ").split())
        return obj.category != "basket" and any(
            f" {food} " in f" {name} " for food in foods
        )

    def inside(obj, basket):
        return (
            abs(obj.pos[0] - basket.pos[0]) < basket.size[0] / 2
            and abs(obj.pos[1] - basket.pos[1]) < basket.size[1] / 2
            and obj.pos[2] - obj.size[2] / 2 < basket.pos[2] + basket.size[2] / 2
        )

    for _ in range(3):
        objects = robot.objects()
        basket = next(obj for obj in objects if obj.category == "basket")
        pending = [obj for obj in objects if breakfast(obj) and not inside(obj, basket)]
        if not pending:
            return
        for obj in sorted(pending, key=lambda obj: obj.size[2], reverse=True):
            robot.grasp(obj)
            robot.place_on(basket)
