def program(robot):
    foods = (
        "cereal", "milk", "orange juice", "apple juice", "coffee", "tea",
        "bread", "toast", "oatmeal", "oats", "pancake", "pancakes", "waffle",
        "waffles", "egg", "eggs", "bacon", "yogurt", "bagel", "bagels",
        "croissant", "butter", "jam", "marmalade", "breakfast", "granola",
        "cream cheese",
    )
    objects = robot.objects()
    basket = next(obj for obj in objects if obj.category == "basket")
    x, y, z = basket.pos
    width, depth, height = basket.size

    def breakfast(obj):
        name = " " + obj.description.lower().replace("-", " ") + " "
        return obj.category != "basket" and any(f" {food} " in name for food in foods)

    def inside(obj):
        px, py, pz = obj.pos
        return (abs(px - x) < width / 2 and abs(py - y) < depth / 2
                and z - height / 2 <= pz <= z + max(height, obj.size[2]) / 2)

    for obj in sorted(filter(breakfast, objects), key=lambda obj: -obj.size[2]):
        robot.grasp(obj)
        robot.place_on(basket)

    for _ in range(2):
        for obj in filter(breakfast, robot.objects()):
            if inside(obj):
                continue
            dx, dy, _ = obj.size
            sx, sy = (width - dx) / 2 - 0.005, (depth - dy) / 2 - 0.005
            occupied = [other for other in robot.objects() if breakfast(other) and inside(other)]
            spot = next(((px, py)
                         for px in (x - sx, x + sx, x)
                         for py in (y - sy, y + sy, y)
                         if sx >= 0 and sy >= 0 and all(
                             abs(px - other.pos[0]) >= (dx + other.size[0]) / 2
                             or abs(py - other.pos[1]) >= (dy + other.size[1]) / 2
                             for other in occupied)), None)
            robot.grasp(obj)
            if spot is None:
                robot.place_on(basket)
            else:
                robot.place_at(*spot)
