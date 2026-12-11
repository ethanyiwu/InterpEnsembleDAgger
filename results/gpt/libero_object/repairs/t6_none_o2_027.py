def program(robot):
    breakfast = (
        "cereal", "milk", "orange juice", "apple juice", "coffee", "tea",
        "bread", "toast", "oatmeal", "oats", "pancake", "pancakes",
        "waffle", "waffles", "egg", "eggs", "bacon", "yogurt", "bagel",
        "bagels", "croissant", "butter", "jam", "marmalade", "breakfast",
        "granola", "cream cheese",
    )

    def scene():
        objects = robot.objects()
        basket = next(obj for obj in objects if obj.category == "basket")
        items = [
            obj for obj in objects if obj is not basket
            and any(f" {food} " in f" {obj.description.lower().replace('-', ' ')} "
                    for food in breakfast)
        ]
        return basket, sorted(items, key=lambda obj: obj.size[2], reverse=True)

    def inside(obj, basket):
        bottom = obj.pos[2] - obj.size[2] / 2
        return (
            all(abs(obj.pos[i] - basket.pos[i]) < basket.size[i] / 2 for i in (0, 1))
            and abs(bottom - basket.pos[2]) < basket.size[2] / 2
        )

    basket, items = scene()
    homes = [obj.pos[:2] for obj in items if not inside(obj, basket)]

    for attempt in range(3):
        basket, items = scene()
        if all(inside(obj, basket) for obj in items):
            return

        if attempt == 2:
            for obj in items:
                if not inside(obj, basket):
                    continue
                occupied = robot.objects()
                for x, y in homes:
                    if all(abs(x - other.pos[0]) > (obj.size[0] + other.size[0]) / 2
                           or abs(y - other.pos[1]) > (obj.size[1] + other.size[1]) / 2
                           for other in occupied):
                        robot.grasp(obj)
                        robot.place_at(x, y)
                        break
            basket, items = scene()
            items.reverse()

        for obj in items:
            if not inside(obj, basket):
                robot.grasp(obj)
                robot.place_on(basket)
