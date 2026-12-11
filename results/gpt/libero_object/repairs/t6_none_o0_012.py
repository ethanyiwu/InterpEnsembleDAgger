def program(robot):
    breakfast = (
        "cereal|milk|orange juice|apple juice|coffee|tea|bread|toast|oatmeal|"
        "oats|pancake|pancakes|waffle|waffles|egg|eggs|bacon|yogurt|bagel|"
        "bagels|croissant|butter|jam|marmalade|breakfast|granola|cream cheese"
    ).split("|")

    for _ in range(4):
        objects = robot.objects()
        basket = next(obj for obj in objects if obj.category == "basket")
        bx, by, bz = basket.pos
        dx, dy, dz = basket.size
        pending = []

        for obj in objects:
            if obj.category == "basket":
                continue
            description = " " + " ".join(
                obj.description.lower().replace("-", " ").replace("_", " ").split()
            ) + " "
            if not any(f" {item} " in description for item in breakfast):
                continue
            x, y, z = obj.pos
            if (abs(x - bx) < dx / 2 and abs(y - by) < dy / 2
                    and z > bz - dz / 2 and z - obj.size[2] / 2 < bz + dz / 2):
                continue
            pending.append(obj)

        if not pending:
            return
        for obj in sorted(pending, key=lambda obj: obj.size[2], reverse=True):
            try:
                robot.grasp(obj)
            except PrimitiveError:
                continue
            robot.place_on(basket)
