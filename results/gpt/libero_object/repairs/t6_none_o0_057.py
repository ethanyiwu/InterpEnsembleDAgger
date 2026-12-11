def program(robot):
    foods = (
        "cereal|milk|orange juice|apple juice|coffee|tea|bread|toast|oatmeal|"
        "oats|pancake|pancakes|waffle|waffles|egg|eggs|bacon|yogurt|bagel|"
        "bagels|croissant|butter|jam|marmalade|breakfast|granola|cream cheese"
    ).split("|")

    def breakfast(obj):
        name = " " + " ".join(obj.description.lower().replace("-", " ").split()) + " "
        return obj.category != "basket" and any(f" {food} " in name for food in foods)

    scene = robot.objects()
    basket = next(obj for obj in scene if obj.category == "basket")
    items = [obj for obj in scene if breakfast(obj)]

    if len(items) > 1:
        for margin in (0.008, 0):
            for axis in (0, 1):
                cross = 1 - axis
                rows, widths = [], []
                for obj in sorted(items, key=lambda obj: obj.size[cross], reverse=True):
                    width = obj.size[axis] + margin
                    if not rows or widths[-1] + width + margin >= basket.size[axis]:
                        rows.append([])
                        widths.append(0)
                    rows[-1].append(obj)
                    widths[-1] += width

                depths = [row[0].size[cross] for row in rows]
                row_gap = (basket.size[cross] - sum(depths)) / (len(rows) + 1)
                if row_gap <= margin or max(widths) + margin >= basket.size[axis]:
                    continue

                edge = basket.pos[cross] - basket.size[cross] / 2 + row_gap
                for row, depth in zip(rows, depths):
                    gap = (basket.size[axis] - sum(obj.size[axis] for obj in row)) / (len(row) + 1)
                    start = basket.pos[axis] - basket.size[axis] / 2 + gap
                    for obj in row:
                        point = [0, 0]
                        point[axis] = start + obj.size[axis] / 2
                        point[cross] = edge + depth / 2
                        robot.grasp(obj)
                        robot.place_at(*point)
                        start += obj.size[axis] + gap
                    edge += depth + row_gap
                return

    for obj in sorted(items, key=lambda obj: obj.size[2], reverse=True):
        robot.grasp(obj)
        robot.place_on(basket)
