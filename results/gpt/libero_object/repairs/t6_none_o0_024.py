def program(robot):
    breakfast = (
        "cereal|milk|orange juice|apple juice|coffee|tea|bread|toast|oatmeal|"
        "oats|pancake|pancakes|waffle|waffles|egg|eggs|bacon|yogurt|bagel|"
        "bagels|croissant|butter|jam|marmalade|breakfast|granola|cream cheese"
    ).split("|")

    def is_breakfast(obj):
        words = obj.description.lower().replace("-", " ").split()
        description = " " + " ".join(words) + " "
        return obj.category != "basket" and any(
            f" {item} " in description for item in breakfast
        )

    def inside(obj, basket):
        x, y, z = basket.pos
        dx, dy, dz = basket.size
        bottom = obj.pos[2] - obj.size[2] / 2
        return (
            abs(obj.pos[0] - x) < dx / 2
            and abs(obj.pos[1] - y) < dy / 2
            and z - dz / 2 - 0.01 <= bottom < z + dz / 2
        )

    for attempt in range(5):
        objects = robot.objects()
        basket = next(obj for obj in objects if obj.category == "basket")
        targets = [obj for obj in objects if is_breakfast(obj)]
        remaining = [obj for obj in targets if not inside(obj, basket)]
        if not remaining:
            return

        # If individual retries fail, try loading the basket in reverse order.
        reorder = attempt == 2
        for obj in sorted(
            targets if reorder else remaining,
            key=lambda obj: obj.size[2],
            reverse=not reorder,
        ):
            try:
                robot.grasp(obj)
            except PrimitiveError:
                continue
            robot.place_on(basket)
