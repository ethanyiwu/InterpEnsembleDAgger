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
        return obj.category != "basket" and any(f" {food} " in f" {name} " for food in foods)

    items = sorted(filter(breakfast, objects), key=lambda obj: -obj.size[2])
    axes = (0, 1)

    def spacing(obj, other, axis):
        return (obj.size[axis] + other.size[axis]) / 2 + 0.003

    def pack(remaining, layout):
        if not remaining:
            return layout
        obj = remaining[0]
        limits = [(basket.size[a] - obj.size[a]) / 2 - 0.005 for a in axes]
        choices = [[0, -limit, limit] for limit in limits]
        for other, point in layout:
            for a in axes:
                gap = spacing(obj, other, a)
                choices[a].extend((point[a] - gap, point[a] + gap))
        for x in choices[0]:
            for y in choices[1]:
                point = (x, y)
                if all(abs(point[a]) <= limits[a] for a in axes) and all(
                    any(abs(point[a] - pos[a]) + 1e-9 >= spacing(obj, other, a) for a in axes)
                    for other, pos in layout
                ):
                    result = pack(remaining[1:], layout + [(obj, point)])
                    if result is not None:
                        return result

    if len(items) > 1 and sum(obj.size[2] for obj in items) >= basket.size[2]:
        bx, by, _ = basket.pos
        for anchor in items:
            if any(anchor.size[a] > basket.size[a] for a in axes):
                continue
            layout = pack([obj for obj in items if obj is not anchor], [(anchor, (0, 0))])
            if layout is not None:
                for obj, (x, y) in sorted(layout, key=lambda entry: entry[0].size[2]):
                    robot.grasp(obj)
                    if obj is anchor:
                        robot.place_on(basket)
                    else:
                        robot.place_at(bx + x, by + y)
                return

    for obj in items:
        robot.grasp(obj)
        robot.place_on(basket)
