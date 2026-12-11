def program(robot):
    basket = next(obj for obj in robot.objects() if obj.category == "basket")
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

    def in_basket(obj):
        x, y, z = obj.pos
        bx, by, bz = basket.pos
        dx, dy, dz = basket.size
        return (abs(x - bx) < dx / 2 and abs(y - by) < dy / 2
                and z - obj.size[2] / 2 < bz + dz / 2)

    for attempt in range(3):
        items = [obj for obj in robot.objects() if breakfast(obj)]
        pending = [obj for obj in items if not in_basket(obj)]
        if not pending:
            return
        # If retrying the displaced items failed, reverse the loading order.
        order = items if attempt == 2 else pending
        for obj in sorted(order, key=lambda obj: obj.size[2], reverse=attempt < 2):
            try:
                robot.grasp(obj)
            except PrimitiveError:
                continue
            robot.place_on(basket)
