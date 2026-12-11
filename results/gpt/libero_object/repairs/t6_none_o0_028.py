def program(robot):
    breakfast = (
        "cereal|milk|orange juice|apple juice|coffee|tea|bread|toast|oatmeal|"
        "oats|pancake|pancakes|waffle|waffles|egg|eggs|bacon|yogurt|bagel|"
        "bagels|croissant|butter|jam|marmalade|breakfast|granola|cream cheese"
    ).split("|")

    for attempt in range(4):
        objects = robot.objects()
        basket = next(obj for obj in objects if obj.category == "basket")
        x, y, z = basket.pos
        dx, dy, dz = basket.size
        pending = []

        for obj in objects:
            name = " " + " ".join(obj.description.lower().replace("-", " ").split()) + " "
            if obj.category == "basket" or not any(f" {item} " in name for item in breakfast):
                continue
            ox, oy, oz = obj.pos
            if (abs(ox - x) < dx / 2 and abs(oy - y) < dy / 2
                    and z - dz / 2 <= oz and oz - obj.size[2] / 2 < z + dz / 2):
                continue
            pending.append(obj)

        if not pending:
            return
        for obj in sorted(pending, key=lambda obj: obj.size[2], reverse=attempt % 2 == 0):
            try:
                robot.grasp(obj)
            except PrimitiveError:
                continue
            robot.place_on(basket)
