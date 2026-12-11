def program(robot):
    foods = (
        "cereal|milk|orange juice|apple juice|coffee|tea|bread|toast|oatmeal|"
        "oats|pancake|pancakes|waffle|waffles|egg|eggs|bacon|yogurt|bagel|"
        "bagels|croissant|butter|jam|marmalade|breakfast|granola|cream cheese"
    ).split("|")

    def is_breakfast(obj):
        name = " " + " ".join(obj.description.lower().replace("-", " ").split()) + " "
        return obj.category != "basket" and any(f" {food} " in name for food in foods)

    def in_basket(obj, basket):
        x, y, z = obj.pos
        bx, by, bz = basket.pos
        width, depth, height = basket.size
        return (
            abs(x - bx) < width / 2
            and abs(y - by) < depth / 2
            and z - obj.size[2] / 2 < bz + height / 2
        )

    for attempt in range(4):
        scene = robot.objects()
        basket = next(obj for obj in scene if obj.category == "basket")
        pending = [
            obj for obj in scene
            if is_breakfast(obj) and (attempt == 0 or not in_basket(obj, basket))
        ]
        if not pending:
            return
        pending.sort(key=lambda obj: obj.size[2], reverse=attempt % 2 == 0)
        for obj in pending:
            try:
                robot.grasp(obj)
            except PrimitiveError:
                continue
            robot.place_on(basket)
