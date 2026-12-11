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

    items = sorted(filter(breakfast, objects), key=lambda obj: -obj.size[0])
    width, depth, _ = basket.size
    x, y, _ = basket.pos

    def pack(boxes, gap):
        if len(boxes) == len(items):
            return boxes
        w, d = items[len(boxes)].size[:2]
        for left in [0.0] + [a + bw + gap for a, b, bw, bd in boxes]:
            for front in [0.0] + [b + bd + gap for a, b, bw, bd in boxes]:
                if left + w > width or front + d > depth:
                    continue
                if all(
                    left >= a + bw + gap or a >= left + w + gap
                    or front >= b + bd + gap or b >= front + d + gap
                    for a, b, bw, bd in boxes
                ):
                    result = pack(boxes + [(left, front, w, d)], gap)
                    if result is not None:
                        return result

    layout = (pack([], 0.02) or pack([], 0.006)) if len(items) > 1 else None
    if layout is None:
        for obj in sorted(items, key=lambda obj: -obj.size[2]):
            robot.grasp(obj)
            robot.place_on(basket)
        return

    x -= max(a + w for a, b, w, d in layout) / 2
    y -= max(b + d for a, b, w, d in layout) / 2
    for obj, (a, b, w, d) in sorted(zip(items, layout), key=lambda pair: pair[0].size[2]):
        robot.grasp(obj)
        robot.place_at(x + a + w / 2, y + b + d / 2)
