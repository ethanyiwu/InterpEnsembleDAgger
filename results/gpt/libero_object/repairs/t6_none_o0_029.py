def program(robot):
    objects = robot.objects()
    basket = next(obj for obj in objects if obj.category == "basket")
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

    items = [obj for obj in objects if breakfast(obj)]
    staging = [obj.pos[:2] for obj in items]
    x, y, z = basket.pos
    width, depth, height = basket.size

    for obj in sorted(items, key=lambda obj: -obj.size[2]):
        robot.grasp(obj)
        robot.place_on(basket)

    placed = [obj for obj in robot.objects() if breakfast(obj)]
    if len(placed) != 4 or all(
        abs(obj.pos[0] - x) <= width / 2
        and abs(obj.pos[1] - y) <= depth / 2
        and abs(obj.pos[2] - z) <= height / 2
        for obj in placed
    ):
        return

    a, b, c, d = sorted(items, key=lambda obj: -obj.size[0])
    left, right = a.size[0], c.size[0]
    front = max(a.size[1], c.size[1])
    back = max(b.size[1], d.size[1])
    gap = 0.006
    if left + right + gap > width or front + back + gap > depth:
        return

    for obj, spot in zip(sorted(placed, key=lambda obj: -obj.pos[2]), staging):
        robot.grasp(obj)
        robot.place_at(*spot)

    xs = (x - (right + gap) / 2, x + (left + gap) / 2)
    ys = (y - (back + gap) / 2, y + (front + gap) / 2)
    staged = sorted(
        (obj for obj in robot.objects() if breakfast(obj)),
        key=lambda obj: -obj.size[0],
    )
    for i, obj in enumerate(staged):
        robot.grasp(obj)
        robot.place_at(xs[i // 2], ys[i % 2])
