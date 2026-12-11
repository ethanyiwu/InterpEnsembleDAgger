def program(robot):
    foods = (
        "cereal|milk|orange juice|apple juice|coffee|tea|bread|toast|oatmeal|"
        "oats|pancake|pancakes|waffle|waffles|egg|eggs|bacon|yogurt|bagel|"
        "bagels|croissant|butter|jam|marmalade|breakfast|granola|cream cheese"
    ).split("|")

    def breakfast(obj):
        name = " " + " ".join(obj.description.lower().replace("-", " ").split()) + " "
        return obj.category != "basket" and any(f" {food} " in name for food in foods)

    scene = robot.objects()
    basket = next(obj for obj in scene if obj.category == "basket")
    for obj in sorted(filter(breakfast, scene), key=lambda obj: obj.size[2], reverse=True):
        robot.grasp(obj)
        robot.place_on(basket)

    def inside(obj):
        return (
            all(abs(obj.pos[i] - basket.pos[i]) + obj.size[i] / 2 <= basket.size[i] / 2
                for i in (0, 1))
            and abs(obj.pos[2] - obj.size[2] / 2 - basket.pos[2]) < basket.size[2] / 2
        )

    items = sorted(filter(breakfast, robot.objects()), key=lambda obj: obj.pos[2], reverse=True)
    if len(items) != 2 or all(map(inside, items)):
        return

    for axis in sorted((0, 1), key=lambda i: basket.size[i], reverse=True):
        spare = basket.size[axis] - sum(obj.size[axis] for obj in items)
        if spare <= 0 or max(obj.size[1 - axis] for obj in items) >= basket.size[1 - axis]:
            continue
        for side, obj in zip((-1, 1), items):
            point = list(basket.pos[:2])
            point[axis] += side * ((basket.size[axis] - obj.size[axis]) / 2 - spare / 8)
            robot.grasp(obj)
            robot.place_at(*point)
        break
