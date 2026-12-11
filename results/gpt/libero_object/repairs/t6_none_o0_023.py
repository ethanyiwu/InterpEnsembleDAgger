def program(robot):
    breakfast = (
        "cereal|milk|orange juice|apple juice|coffee|tea|bread|toast|oatmeal|"
        "oats|pancake|pancakes|waffle|waffles|egg|eggs|bacon|yogurt|bagel|"
        "bagels|croissant|butter|jam|marmalade|breakfast|granola|cream cheese"
    ).split("|")

    def is_breakfast(obj):
        description = " " + " ".join(obj.description.lower().replace("-", " ").split()) + " "
        return obj.category != "basket" and any(f" {item} " in description for item in breakfast)

    for _ in range(4):
        objects = robot.objects()
        basket = next(obj for obj in objects if obj.category == "basket")
        bx, by, bz = basket.pos
        width, depth, height = basket.size

        def inside(obj):
            x, y, z = obj.pos
            bottom = z - obj.size[2] / 2
            return (
                abs(x - bx) < width / 2
                and abs(y - by) < depth / 2
                and bz - height / 2 - 0.005 <= bottom < bz + height / 2
            )

        pending = [obj for obj in objects if is_breakfast(obj) and not inside(obj)]
        if not pending:
            return

        for obj in sorted(pending, key=lambda obj: -obj.size[2]):
            try:
                robot.grasp(obj)
            except PrimitiveError:
                continue
            robot.place_on(basket)
