def program(robot):
    breakfast = (
        "cereal", "milk", "orange juice", "apple juice", "coffee", "tea",
        "bread", "toast", "oatmeal", "oats", "pancake", "pancakes",
        "waffle", "waffles", "egg", "eggs", "bacon", "yogurt",
        "bagel", "bagels", "croissant", "butter", "jam", "marmalade",
        "breakfast", "granola", "cream cheese",
    )

    def is_breakfast(obj):
        name = " " + obj.description.lower().replace("-", " ") + " "
        return obj.category != "basket" and any(f" {food} " in name for food in breakfast)

    objects = robot.objects()
    basket = next(obj for obj in objects if obj.category == "basket")
    bx, by, bz = basket.pos
    width, depth, height = basket.size
    rim = bz + height / 2

    items = sorted(filter(is_breakfast, objects), key=lambda obj: -obj.size[2])
    for obj in items:
        robot.grasp(obj)
        robot.place_on(basket)

    for name in dict.fromkeys(obj.description for obj in items):
        scene = robot.objects()
        for obj in scene:
            if obj.description != name or not is_breakfast(obj):
                continue
            x, y, z = obj.pos
            dx, dy, dz = obj.size
            if abs(x - bx) < width / 2 and abs(y - by) < depth / 2 and z + dz / 2 <= rim:
                continue

            room_x, room_y = (width - dx) / 2, (depth - dy) / 2
            if min(room_x, room_y) <= 0:
                continue
            others = [o for o in robot.objects() if o.category != "basket"
                      and (o.description, o.pos) != (obj.description, obj.pos)]

            def clearance(point):
                px, py = point
                gaps = [room_x - abs(px - bx), room_y - abs(py - by)]
                for other in others:
                    ox, oy, _ = other.pos
                    ow, od, _ = other.size
                    gaps.append(max(abs(px - ox) - (dx + ow) / 2,
                                    abs(py - oy) - (dy + od) / 2))
                return min(gaps)

            points = ((bx + i * room_x / 8, by + j * room_y / 8)
                      for i in range(-7, 8) for j in range(-7, 8))
            point = max(points, key=clearance)
            if clearance(point) > 0:
                robot.grasp(obj)
                robot.place_at(*point)
