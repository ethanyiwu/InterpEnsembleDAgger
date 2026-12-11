def program(robot):
    breakfast = (
        "cereal", "milk", "orange juice", "apple juice", "coffee", "tea",
        "bread", "toast", "oatmeal", "oats", "pancake", "pancakes",
        "waffle", "waffles", "egg", "eggs", "bacon", "yogurt",
        "bagel", "bagels", "croissant", "butter", "jam", "marmalade",
        "breakfast", "granola", "cream cheese",
    )

    def scene():
        objects = robot.objects()
        basket = next(obj for obj in objects if obj.category == "basket")
        items = [
            obj for obj in objects if obj.category != "basket"
            and any(f" {food} " in f" {obj.description.lower().replace('-', ' ')} "
                    for food in breakfast)
        ]
        return basket, items

    basket, items = scene()
    for obj in sorted(items, key=lambda obj: obj.size[2], reverse=True):
        try:
            robot.grasp(obj)
        except PrimitiveError:
            continue
        robot.place_on(basket)

    gap = 0.004
    for _ in range(2):
        basket, items = scene()
        bx, by, bz = basket.pos
        width, depth, height = basket.size
        if all(
            abs(obj.pos[0] - bx) + obj.size[0] / 2 <= width / 2
            and abs(obj.pos[1] - by) + obj.size[1] / 2 <= depth / 2
            and obj.pos[2] - obj.size[2] / 2 < bz + height / 2 - gap
            for obj in items
        ):
            return

        rows = []
        row_width = width
        for obj in sorted(items, key=lambda obj: obj.size[1], reverse=True):
            if row_width + gap + obj.size[0] > width - 2 * gap:
                rows.append([])
                row_width = -gap
            rows[-1].append(obj)
            row_width += gap + obj.size[0]

        depths = [max(obj.size[1] for obj in row) for row in rows]
        used_depth = sum(depths) + gap * (len(rows) - 1)
        if used_depth > depth - 2 * gap:
            return

        y = by - used_depth / 2
        for row, row_depth in zip(rows, depths):
            used_width = sum(obj.size[0] for obj in row) + gap * (len(row) - 1)
            x = bx - used_width / 2
            for obj in row:
                try:
                    robot.grasp(obj)
                except PrimitiveError:
                    pass
                else:
                    robot.place_at(x + obj.size[0] / 2, y + row_depth / 2)
                x += obj.size[0] + gap
            y += row_depth + gap
