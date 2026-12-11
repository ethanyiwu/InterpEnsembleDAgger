def program(robot):
    breakfast = (
        "cereal|milk|orange juice|apple juice|coffee|tea|bread|toast|oatmeal|"
        "oats|pancake|pancakes|waffle|waffles|egg|eggs|bacon|yogurt|bagel|"
        "bagels|croissant|butter|jam|marmalade|breakfast|granola|cream cheese"
    ).split("|")

    for direction in (-1, 1, -1):
        objects = robot.objects()
        basket = next(obj for obj in objects if obj.category == "basket")
        bx, by, bz = basket.pos
        dx, dy, dz = basket.size

        for obj in sorted(objects, key=lambda obj: direction * obj.size[2]):
            if obj.category == "basket":
                continue
            name = " ".join(obj.description.lower().replace("-", " ").split())
            if not any(f" {item} " in f" {name} " for item in breakfast):
                continue
            x, y, z = obj.pos
            if abs(x - bx) < dx / 2 and abs(y - by) < dy / 2 and abs(z - bz) < dz / 2:
                continue
            try:
                robot.grasp(obj)
            except PrimitiveError:
                continue
            robot.place_on(basket)
