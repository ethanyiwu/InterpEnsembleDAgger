def program(robot):
    breakfast = (
        "cereal", "milk", "orange juice", "apple juice", "coffee", "tea",
        "bread", "toast", "oatmeal", "oats", "pancake", "pancakes",
        "waffle", "waffles", "egg", "eggs", "bacon", "yogurt",
        "bagel", "bagels", "croissant", "butter", "jam", "marmalade",
        "breakfast", "granola", "cream cheese",
    )

    for _ in range(3):
        objects = robot.objects()
        basket = next(obj for obj in objects if obj.category == "basket")
        bx, by, bz = basket.pos
        width, depth, height = basket.size
        gx, gy, _ = robot.gripper_pos()
        pending = []

        for obj in objects:
            name = " " + obj.description.lower().replace("-", " ") + " "
            if obj is basket or not any(f" {food} " in name for food in breakfast):
                continue
            x, y, z = obj.pos
            if (abs(x - bx) <= width / 2 and abs(y - by) <= depth / 2
                    and abs(z - obj.size[2] / 2 - bz) <= height / 2 + 0.005):
                continue
            pending.append(obj)

        if not pending:
            return
        pending.sort(key=lambda obj: (
            -obj.size[2], (obj.pos[0] - gx) ** 2 + (obj.pos[1] - gy) ** 2
        ))
        for obj in pending:
            try:
                robot.grasp(obj)
            except PrimitiveError:
                continue
            robot.place_on(basket)
