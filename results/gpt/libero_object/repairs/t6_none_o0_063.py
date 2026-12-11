def program(robot):
    foods = (
        "cereal|milk|orange juice|apple juice|coffee|tea|bread|toast|oatmeal|"
        "oats|pancake|pancakes|waffle|waffles|egg|eggs|bacon|yogurt|bagel|"
        "bagels|croissant|butter|jam|marmalade|breakfast|granola|cream cheese"
    ).split("|")

    def is_breakfast(obj):
        name = " " + " ".join(obj.description.lower().replace("-", " ").split()) + " "
        return obj.category != "basket" and any(f" {food} " in name for food in foods)

    for attempt in range(4):
        scene = robot.objects()
        basket = next((obj for obj in scene if obj.category == "basket"), None)
        if basket is None:
            return
        bx, by, bz = basket.pos
        dx, dy, dz = basket.size

        def inside(obj):
            x, y, z = obj.pos
            return (
                abs(x - bx) < dx / 2
                and abs(y - by) < dy / 2
                and bz - dz / 2 <= z < bz + (dz + obj.size[2]) / 2
            )

        items = [obj for obj in scene if is_breakfast(obj)]
        pending = [obj for obj in items if not inside(obj)]
        if not pending:
            return

        reverse_order = attempt == 2
        targets = items if reverse_order else pending
        for obj in sorted(targets, key=lambda obj: obj.size[2], reverse=not reverse_order):
            try:
                robot.grasp(obj)
            except PrimitiveError:
                continue
            robot.place_on(basket)
