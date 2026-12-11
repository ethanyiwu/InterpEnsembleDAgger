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

    for _ in range(3):
        objects = robot.objects()
        basket = next(obj for obj in objects if obj.category == "basket")
        bx, by, bz = basket.pos
        dx, dy, dz = basket.size

        def inside(obj):
            x, y, z = obj.pos
            return (
                abs(x - bx) < dx / 2
                and abs(y - by) < dy / 2
                and z - obj.size[2] / 2 < bz + dz / 2
            )

        pending = [obj for obj in objects if breakfast(obj) and not inside(obj)]
        if not pending:
            return
        for obj in sorted(pending, key=lambda obj: -obj.size[2]):
            try:
                robot.grasp(obj)
            except PrimitiveError:
                continue
            robot.place_on(basket)
