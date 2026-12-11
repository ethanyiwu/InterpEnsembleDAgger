def program(robot):
    objects = robot.objects()
    basket = next(obj for obj in objects if obj.category == "basket")
    breakfast = (
        "cereal", "milk", "orange juice", "apple juice", "coffee", "tea",
        "bread", "toast", "oatmeal", "oats", "pancake", "pancakes",
        "waffle", "waffles", "egg", "eggs", "bacon", "yogurt",
        "bagel", "bagels", "croissant", "butter", "jam", "marmalade",
        "breakfast", "granola", "cream cheese",
    )
    items = [
        obj for obj in objects if obj is not basket
        and any(f" {food} " in f" {obj.description.lower().replace('-', ' ')} "
                for food in breakfast)
    ]

    for obj in sorted(items, key=lambda obj: obj.size[2], reverse=True):
        robot.grasp(obj)
        robot.place_on(basket)

    if len(items) != 2:
        return

    names = {obj.description for obj in items}
    objects = robot.objects()
    basket = next(obj for obj in objects if obj.category == "basket")
    items = [obj for obj in objects if obj.description in names]
    if all(
        abs(obj.pos[i] - basket.pos[i]) + obj.size[i] / 2
        <= basket.size[i] / 2 + 0.003
        for obj in items for i in range(3)
    ):
        return

    for axis in (1, 0):
        other = 1 - axis
        if (sum(obj.size[axis] for obj in items) + 0.02 <= basket.size[axis]
                and max(obj.size[other] for obj in items) + 0.02 <= basket.size[other]
                and max(obj.size[2] for obj in items) <= basket.size[2]):
            for side, obj in zip((-1, 1), sorted(items, key=lambda obj: -obj.pos[2])):
                xy = list(basket.pos[:2])
                xy[axis] += side * ((basket.size[axis] - obj.size[axis]) / 2 - 0.008)
                robot.grasp(obj)
                robot.place_at(*xy)
            return
