def program(robot):
    breakfast = (
        "cereal", "milk", "orange juice", "apple juice", "coffee", "tea",
        "bread", "toast", "oatmeal", "oats", "pancake", "pancakes",
        "waffle", "waffles", "egg", "eggs", "bacon", "yogurt",
        "bagel", "bagels", "croissant", "butter", "jam", "marmalade",
        "breakfast", "granola", "cream cheese",
    )

    def items(objects):
        return [
            obj for obj in objects
            if obj.category != "basket" and any(
                f" {food} " in f" {obj.description.lower().replace('-', ' ')} "
                for food in breakfast
            )
        ]

    objects = robot.objects()
    basket = next(obj for obj in objects if obj.category == "basket")

    def inside(obj):
        return all(
            abs(center - middle) <= width / 2
            for center, middle, width in zip(obj.pos, basket.pos, basket.size)
        )

    def identity(obj):
        return obj.category, obj.description, tuple(obj.size)

    targets = items(objects)
    homes = {identity(obj): obj.pos[:2] for obj in targets if not inside(obj)}
    for obj in sorted(targets, key=lambda obj: obj.size[2], reverse=True):
        if not inside(obj):
            robot.grasp(obj)
            robot.place_on(basket)

    targets = items(robot.objects())
    if all(inside(obj) for obj in targets):
        return

    for obj in targets:
        home = homes.pop(identity(obj), None) if inside(obj) else None
        if home is not None:
            robot.grasp(obj)
            robot.place_at(*home)

    targets = items(robot.objects())
    for obj in sorted(targets, key=lambda obj: obj.size[2]):
        if not inside(obj):
            support = max(
                (item for item in items(robot.objects()) if inside(item)),
                key=lambda item: item.pos[2] + item.size[2] / 2,
                default=basket,
            )
            robot.grasp(obj)
            robot.place_on(support)
