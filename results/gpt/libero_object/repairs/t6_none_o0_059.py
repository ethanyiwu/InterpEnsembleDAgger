def program(robot):
    foods = (
        "cereal|milk|orange juice|apple juice|coffee|tea|bread|toast|oatmeal|"
        "oats|pancake|pancakes|waffle|waffles|egg|eggs|bacon|yogurt|bagel|"
        "bagels|croissant|butter|jam|marmalade|breakfast|granola|cream cheese"
    ).split("|")

    def is_food(obj):
        name = " " + " ".join(obj.description.lower().replace("-", " ").split()) + " "
        return obj.category != "basket" and any(f" {food} " in name for food in foods)

    scene = robot.objects()
    basket = next(obj for obj in scene if obj.category == "basket")
    x, y, z = basket.pos
    width, depth, height = basket.size

    def inside(obj):
        px, py, pz = obj.pos
        return (abs(px - x) < width / 2 and abs(py - y) < depth / 2
                and z - height / 2 < pz
                and pz - obj.size[2] / 2 < z + height / 2 - 0.005)

    for obj in sorted(filter(is_food, scene), key=lambda obj: obj.size[2], reverse=True):
        if not inside(obj):
            robot.grasp(obj)
            robot.place_on(basket)

    items = list(filter(is_food, robot.objects()))
    if all(map(inside, items)):
        return

    gap, margin = 0.005, 0.01
    rows = [[]]
    row_width = 0
    for obj in sorted(items, key=lambda obj: obj.size[1], reverse=True):
        if obj.size[0] > width - 2 * margin:
            return
        if row_width + obj.size[0] > width - 2 * margin:
            rows.append([])
            row_width = 0
        rows[-1].append(obj)
        row_width += obj.size[0] + gap

    heights = [max(obj.size[1] for obj in row) for row in rows]
    packed_depth = sum(heights) + gap * (len(rows) - 1)
    if packed_depth > depth - 2 * margin:
        return

    placements = []
    py = y - packed_depth / 2
    for row, row_height in zip(rows, heights):
        packed_width = sum(obj.size[0] for obj in row) + gap * (len(row) - 1)
        px = x - packed_width / 2
        for obj in row:
            placements.append((obj, px + obj.size[0] / 2, py + row_height / 2))
            px += obj.size[0] + gap
        py += row_height + gap

    for obj, px, py in sorted(placements, key=lambda entry: entry[0].pos[2], reverse=True):
        robot.grasp(obj)
        robot.place_at(px, py)
