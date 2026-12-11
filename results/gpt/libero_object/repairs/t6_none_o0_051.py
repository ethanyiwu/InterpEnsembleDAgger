def program(robot):
    foods = (
        "cereal|milk|orange juice|apple juice|coffee|tea|bread|toast|oatmeal|"
        "oats|pancake|pancakes|waffle|waffles|egg|eggs|bacon|yogurt|bagel|"
        "bagels|croissant|butter|jam|marmalade|breakfast|granola|cream cheese"
    ).split("|")

    objects = robot.objects()
    basket = next(obj for obj in objects if obj.category == "basket")
    x, y, z = basket.pos
    dx, dy, dz = basket.size

    def needs_placement(obj):
        name = " " + " ".join(obj.description.lower().replace("-", " ").split()) + " "
        if obj.category == "basket" or not any(f" {food} " in name for food in foods):
            return False
        ox, oy, oz = obj.pos
        return not (
            abs(ox - x) < dx / 2
            and abs(oy - y) < dy / 2
            and oz - obj.size[2] / 2 < z + dz / 2
        )

    for attempt in range(4):
        pending = sorted(filter(needs_placement, objects),
                         key=lambda obj: obj.size[2], reverse=attempt % 2 == 0)
        if not pending:
            return
        for obj in pending:
            try:
                robot.grasp(obj)
            except PrimitiveError:
                continue
            robot.place_on(basket)
        objects = robot.objects()
