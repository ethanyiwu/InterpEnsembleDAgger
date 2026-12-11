def program(robot):
    breakfast = (
        "cereal|milk|orange juice|apple juice|coffee|tea|bread|toast|"
        "oatmeal|oats|pancake|pancakes|waffle|waffles|egg|eggs|bacon|"
        "yogurt|bagel|bagels|croissant|butter|jam|marmalade|breakfast|"
        "granola|cream cheese"
    ).split("|")

    def scene():
        objects = robot.objects()
        basket = next(obj for obj in objects if obj.category == "basket")
        items = [
            obj for obj in objects
            if obj.category != "basket" and any(
                f" {food} " in f" {obj.description.lower().replace('-', ' ')} "
                for food in breakfast
            )
        ]
        return basket, items

    def inside(obj, basket):
        return all(
            abs(obj.pos[i] - basket.pos[i]) <= basket.size[i] / 2
            for i in (0, 1, 2)
        )

    basket, items = scene()
    original_positions = {}
    for obj in items:
        original_positions.setdefault(obj.description, []).append(obj.pos[:2])

    for attempt in range(3):
        if attempt == 0:
            items.sort(key=lambda obj: obj.size[2], reverse=True)
        else:
            missed = {obj.description for obj in items if not inside(obj, basket)}
            items.sort(
                key=lambda obj: (
                    attempt == 1 and obj.description in missed,
                    obj.size[0] * obj.size[1],
                ),
                reverse=True,
            )
            spots = {name: positions[:] for name, positions in original_positions.items()}
            for obj in items:
                x, y = spots[obj.description].pop()
                robot.grasp(obj)
                robot.place_at(x, y)
            basket, staged = scene()
            order = [obj.description for obj in items]
            items = sorted(staged, key=lambda obj: order.index(obj.description))

        for obj in items:
            robot.grasp(obj)
            robot.place_on(basket)

        basket, items = scene()
        if all(inside(obj, basket) for obj in items):
            return
