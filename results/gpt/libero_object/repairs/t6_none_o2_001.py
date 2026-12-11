def program(robot):
    breakfast = (
        "cereal|milk|orange juice|apple juice|coffee|tea|bread|toast|oatmeal|"
        "oats|pancake|pancakes|waffle|waffles|egg|eggs|bacon|yogurt|bagel|"
        "bagels|croissant|butter|jam|marmalade|breakfast|granola"
    ).split("|")

    for _ in range(3):
        objects = robot.objects()
        basket = next(o for o in objects if o.category == "basket")
        x, y, z = basket.pos
        dx, dy, dz = basket.size
        pending = []

        for obj in objects:
            description = " " + obj.description.lower().replace("-", " ") + " "
            if obj is basket or not any(f" {word} " in description for word in breakfast):
                continue
            ox, oy, oz = obj.pos
            if (abs(ox - x) < dx / 2 and abs(oy - y) < dy / 2
                    and z - dz / 2 < oz
                    and oz - obj.size[2] / 2 < z + dz / 2):
                continue
            pending.append(obj)

        if not pending:
            break
        for obj in sorted(pending, key=lambda o: o.size[2], reverse=True):
            robot.grasp(obj)
            robot.place_on(basket)
