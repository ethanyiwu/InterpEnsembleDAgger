def program(robot):
    breakfast = (
        "cereal|milk|orange juice|apple juice|coffee|tea|bread|toast|oatmeal|"
        "oats|pancake|pancakes|waffle|waffles|egg|eggs|bacon|yogurt|bagel|"
        "bagels|croissant|butter|jam|marmalade|breakfast|granola|cream cheese"
    ).split("|")
    basket = next(obj for obj in robot.objects() if obj.category == "basket")

    def in_basket(obj):
        return all(
            abs(obj.pos[i] - basket.pos[i]) < basket.size[i] / 2
            for i in range(3)
        )

    for attempt in range(3):
        pending = []
        for obj in robot.objects():
            if obj.category == "basket" or in_basket(obj):
                continue
            words = " " + " ".join(obj.description.lower().replace("-", " ").split()) + " "
            if any(f" {item} " in words for item in breakfast):
                pending.append(obj)

        if not pending:
            break

        for obj in sorted(pending, key=lambda item: item.size[2], reverse=True):
            spot = None
            if attempt:
                occupied = [item for item in robot.objects()
                            if item.category != "basket" and in_basket(item)]
                dx, dy = (0.45 * (basket.size[i] - obj.size[i]) for i in range(2))
                if dx > 0 and dy > 0:
                    x, y, _ = basket.pos
                    offsets = [(0, dy), (0, -dy), (dx, 0), (-dx, 0),
                               (dx, dy), (-dx, dy), (dx, -dy), (-dx, -dy)]
                    if attempt == 2:
                        offsets.reverse()
                    spot = next(
                        ((x + u, y + v) for u, v in offsets if all(
                            abs(x + u - item.pos[0]) >= (obj.size[0] + item.size[0]) / 2
                            or abs(y + v - item.pos[1]) >= (obj.size[1] + item.size[1]) / 2
                            for item in occupied
                        )), None
                    )

            try:
                robot.grasp(obj)
            except PrimitiveError:
                continue
            if spot is None:
                robot.place_on(basket)
            else:
                robot.place_at(*spot)
