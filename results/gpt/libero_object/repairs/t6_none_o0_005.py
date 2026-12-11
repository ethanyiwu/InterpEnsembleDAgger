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
        description = " " + obj.description.lower().replace("-", " ") + " "
        if obj is basket or not any(f" {item} " in description for item in breakfast):
            continue

        occupants = [
            other for other in robot.objects()
            if other.category != "basket"
            and abs(other.pos[0] - bx) < width / 2
            and abs(other.pos[1] - by) < depth / 2
        ]
        robot.grasp(obj)
        robot.place_on(basket)
        if not occupants:
            continue

        placed = min(
            (other for other in robot.objects() if other.description == obj.description),
            key=lambda other: (
                other is not obj,
                (other.pos[0] - bx) ** 2 + (other.pos[1] - by) ** 2,
                -other.pos[2],
            ),
        )
        dx, dy, dz = placed.size
        if (placed.pos[2] + dz / 2 <= rim
                and abs(placed.pos[0] - bx) + dx / 2 <= width / 2
                and abs(placed.pos[1] - by) + dy / 2 <= depth / 2):
            continue

        sx, sy = (width - dx) / 2 - 0.008, (depth - dy) / 2 - 0.008
        if min(sx, sy) < 0:
            continue
        for x, y in ((bx, by - sy), (bx, by + sy), (bx - sx, by), (bx + sx, by)):
            if all(
                abs(x - other.pos[0]) >= (dx + other.size[0]) / 2 + 0.003
                or abs(y - other.pos[1]) >= (dy + other.size[1]) / 2 + 0.003
                for other in occupants
            ):
                robot.grasp(placed)
                robot.place_at(x, y)
                break
