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

    items = sorted(filter(breakfast, objects), key=lambda obj: -obj.size[2])
    if len(items) == 2 and sum(obj.size[2] for obj in items) >= basket.size[2]:
        tall, short = items
        for axis in (1, 0):
            other = 1 - axis
            min_offset = (tall.size[axis] + short.size[axis]) / 2
            max_offset = (basket.size[axis] - short.size[axis]) / 2
            if (
                max_offset - min_offset >= 0.01
                and max(tall.size[other], short.size[other]) + 0.01 <= basket.size[other]
            ):
                xy = list(basket.pos[:2])
                xy[axis] += (min_offset + max_offset) / 2
                robot.grasp(short)
                robot.place_at(*xy)
                items.pop()
                break

    for obj in items:
        robot.grasp(obj)
        robot.place_on(basket)
