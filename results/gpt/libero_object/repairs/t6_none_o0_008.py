def program(robot):
    objects = robot.objects()
    basket = next(obj for obj in objects if obj.category == "basket")
    bx, by, bz = basket.pos
    width, depth, height = basket.size
    floor, rim = bz - height / 2, bz + height / 2
    breakfast = (
        "cereal|milk|orange juice|apple juice|coffee|tea|bread|toast|oatmeal|"
        "oats|pancake|pancakes|waffle|waffles|egg|eggs|bacon|yogurt|bagel|"
        "bagels|croissant|butter|jam|marmalade|breakfast|granola|cream cheese"
    ).split("|")
    occupied = [
        (obj, obj.pos[0], obj.pos[1], obj.pos[2] + obj.size[2] / 2)
        for obj in objects
        if obj.category != "basket"
        and abs(obj.pos[0] - bx) < width / 2
        and abs(obj.pos[1] - by) < depth / 2
    ]

    for obj in sorted(objects, key=lambda obj: obj.size[2], reverse=True):
        description = " " + " ".join(obj.description.lower().replace("-", " ").split()) + " "
        if obj.category == "basket" or not any(f" {item} " in description for item in breakfast):
            continue

        dx, dy, dz = obj.size
        occupied = [entry for entry in occupied if entry[0] is not obj]

        def overlapping_tops(x, y):
            return [
                top for other, ox, oy, top in occupied
                if abs(x - ox) < (dx + other.size[0]) / 2 + 0.003
                and abs(y - oy) < (dy + other.size[1]) / 2 + 0.003
            ]

        support = max(overlapping_tops(bx, by), default=floor)
        slot = None
        if support + dz > rim:
            for margin in (0.008, 0.004):
                sx, sy = (width - dx) / 2 - margin, (depth - dy) / 2 - margin
                if min(sx, sy) < 0:
                    continue
                offsets = [(0, -sy), (0, sy), (-sx, 0), (sx, 0)]
                offsets += [(x, y) for x in (-sx, sx) for y in (-sy, sy)]
                slot = next(
                    ((bx + x, by + y) for x, y in offsets
                     if not overlapping_tops(bx + x, by + y)),
                    None,
                )
                if slot is not None:
                    break

        robot.grasp(obj)
        if slot is None:
            robot.place_on(basket)
            occupied.append((obj, bx, by, support + dz))
        else:
            robot.place_at(*slot)
            occupied.append((obj, *slot, floor + dz))
