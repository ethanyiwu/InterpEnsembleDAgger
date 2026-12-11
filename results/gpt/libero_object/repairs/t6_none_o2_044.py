def program(robot):
    breakfast = (
        "cereal|milk|orange juice|apple juice|coffee|tea|bread|toast|"
        "oatmeal|oats|pancake|pancakes|waffle|waffles|egg|eggs|bacon|"
        "yogurt|bagel|bagels|croissant|butter|jam|marmalade|breakfast|"
        "granola|cream cheese"
    ).split("|")

    def is_breakfast(obj):
        description = " " + obj.description.lower().replace("-", " ") + " "
        return obj.category != "basket" and any(
            f" {item} " in description for item in breakfast
        )

    objects = robot.objects()
    basket = next((obj for obj in objects if obj.category == "basket"), None)
    if basket is None:
        return

    def over_basket(obj):
        return all(abs(obj.pos[i] - basket.pos[i]) < basket.size[i] / 2
                   for i in (0, 1))

    def inside(obj):
        bottom = obj.pos[2] - obj.size[2] / 2
        rim = basket.pos[2] + basket.size[2] / 2
        return over_basket(obj) and bottom < rim - 0.003

    def load(tall_first):
        items = [obj for obj in robot.objects()
                 if is_breakfast(obj) and not inside(obj)]
        for obj in sorted(items, key=lambda obj: obj.size[2], reverse=tall_first):
            try:
                robot.grasp(obj)
            except PrimitiveError:
                continue
            robot.place_on(basket)

    load(True)
    items = [obj for obj in robot.objects() if is_breakfast(obj)]
    if all(inside(obj) for obj in items):
        return

    # Clear the basket using the items' original table positions.
    for obj in items:
        if not over_basket(obj):
            continue
        for start in objects:
            if start.description != obj.description or over_basket(start):
                continue
            if any(all(abs(other.pos[i] - start.pos[i])
                       < (other.size[i] + obj.size[i]) / 2 for i in (0, 1))
                   for other in robot.objects()):
                continue
            try:
                robot.grasp(obj)
            except PrimitiveError:
                break
            robot.place_at(*start.pos[:2])
            break

    load(False)
    load(False)
