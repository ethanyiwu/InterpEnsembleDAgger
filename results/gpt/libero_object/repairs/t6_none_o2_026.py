def program(robot):
    breakfast = (
        "cereal|milk|orange juice|apple juice|coffee|tea|bread|toast|oatmeal|oats|"
        "pancake|pancakes|waffle|waffles|egg|eggs|bacon|yogurt|bagel|bagels|"
        "croissant|butter|jam|marmalade|breakfast|granola|cream cheese"
    ).split("|")

    def food(obj):
        name = " " + obj.description.lower().replace("-", " ") + " "
        return obj.category != "basket" and any(f" {word} " in name for word in breakfast)

    objects = robot.objects()
    basket = next(obj for obj in objects if obj.category == "basket")
    bx, by, bz = basket.pos
    dx, dy, dz = basket.size
    sources = [obj.pos[:2] for obj in objects if food(obj)]

    def inside(obj):
        x, y, z = obj.pos
        bottom = z - obj.size[2] / 2
        return (abs(x - bx) < dx / 2 and abs(y - by) < dy / 2
                and bz - dz / 2 - 0.005 <= bottom < bz + dz / 2)

    def near(obj, spot):
        return math.hypot(obj.pos[0] - spot[0], obj.pos[1] - spot[1]) < 0.02

    items = [obj for obj in objects if food(obj)]
    for attempt in range(2 * len(sources)):
        if attempt:
            free = [spot for spot in sources if not any(near(obj, spot) for obj in items)]
            for obj in sorted(items, key=lambda obj: obj.pos[2], reverse=True):
                if not free or any(near(obj, spot) for spot in sources):
                    continue
                try:
                    robot.grasp(obj)
                except PrimitiveError:
                    continue
                robot.place_at(*free.pop())
            items = [obj for obj in robot.objects() if food(obj)]

        items.sort(key=lambda obj: obj.size[2], reverse=attempt % 2 == 0)
        offset = attempt // 2
        for obj in items[offset:] + items[:offset]:
            if inside(obj):
                continue
            try:
                robot.grasp(obj)
            except PrimitiveError:
                continue
            robot.place_on(basket)

        items = [obj for obj in robot.objects() if food(obj)]
        if all(inside(obj) for obj in items):
            return
