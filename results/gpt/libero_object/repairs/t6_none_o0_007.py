def program(robot):
    objects = robot.objects()
    basket = next(obj for obj in objects if obj.category == "basket")
    bx, by, bz = basket.pos
    width, depth, height = basket.size
    rim = bz + height / 2
    breakfast = (
        "cereal|milk|orange juice|apple juice|coffee|tea|bread|toast|oatmeal|"
        "oats|pancake|pancakes|waffle|waffles|egg|eggs|bacon|yogurt|bagel|"
        "bagels|croissant|butter|jam|marmalade|breakfast|granola|cream cheese"
    ).split("|")

    for obj in sorted(objects, key=lambda obj: obj.size[2], reverse=True):
        description = " " + " ".join(obj.description.lower().replace("-", " ").split()) + " "
        if obj.category == "basket" or not any(f" {item} " in description for item in breakfast):
            continue

        dx, dy, dz = obj.size
        occupants = [
            other for other in robot.objects()
            if other.category != "basket"
            and abs(other.pos[0] - bx) < width / 2
            and abs(other.pos[1] - by) < depth / 2
        ]

        def overlaps(x, y, other):
            return (
                abs(x - other.pos[0]) < (dx + other.size[0]) / 2 + 0.003
                and abs(y - other.pos[1]) < (dy + other.size[1]) / 2 + 0.003
            )

        slot = None
        if any(overlaps(bx, by, other) and
               other.pos[2] + other.size[2] / 2 + dz > rim
               for other in occupants):
            sx = (width - dx) / 2 - 0.008
            sy = (depth - dy) / 2 - 0.008
            if min(sx, sy) >= 0:
                offsets = [(0, -sy), (0, sy), (-sx, 0), (sx, 0)]
                offsets += [(x, y) for x in (-sx, sx) for y in (-sy, sy)]
                slot = next(
                    ((bx + x, by + y) for x, y in offsets
                     if not any(overlaps(bx + x, by + y, other) for other in occupants)),
                    None,
                )

        robot.grasp(obj)
        if slot is None:
            robot.place_on(basket)
        else:
            robot.place_at(*slot)
