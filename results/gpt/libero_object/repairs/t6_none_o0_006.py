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
    offsets = (
        (0, 0), (0, -1), (0, 1), (-1, 0), (1, 0),
        (-1, -1), (-1, 1), (1, -1), (1, 1),
    )

    for obj in sorted(objects, key=lambda obj: obj.size[2], reverse=True):
        description = " " + obj.description.lower().replace("-", " ") + " "
        if obj.category == "basket" or not any(f" {item} " in description for item in breakfast):
            continue

        before = robot.objects()
        old_positions = {tuple(other.pos) for other in before if other.description == obj.description}
        occupants = [
            (tuple(other.pos), tuple(other.size)) for other in before
            if other.category != "basket"
            and (other.description, other.pos) != (obj.description, obj.pos)
            and abs(other.pos[0] - bx) < width / 2
            and abs(other.pos[1] - by) < depth / 2
        ]

        robot.grasp(obj)
        robot.place_on(basket)
        placed = min(
            (other for other in robot.objects() if other.description == obj.description),
            key=lambda other: (
                other is not obj,
                tuple(other.pos) in old_positions,
                (other.pos[0] - bx) ** 2 + (other.pos[1] - by) ** 2,
                -other.pos[2],
            ),
        )
        x, y, z = placed.pos
        dx, dy, dz = placed.size
        sx, sy = (width - dx) / 2, (depth - dy) / 2
        if abs(x - bx) <= sx and abs(y - by) <= sy and z + dz / 2 <= rim:
            continue

        for margin, ox, oy in (
            (margin, ox, oy) for margin in (0.008, 0.001, 0) for ox, oy in offsets
        ):
            if min(sx, sy) < margin:
                continue
            x, y = bx + ox * (sx - margin), by + oy * (sy - margin)
            if all(
                abs(x - px) >= (dx + wx) / 2 + 0.003
                or abs(y - py) >= (dy + wy) / 2 + 0.003
                for (px, py, _), (wx, wy, _) in occupants
            ):
                robot.grasp(placed)
                robot.place_at(x, y)
                break
