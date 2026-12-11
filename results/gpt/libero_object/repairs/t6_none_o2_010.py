def program(robot):
    breakfast = (
        "cereal", "milk", "orange juice", "apple juice", "coffee", "tea",
        "bread", "toast", "oatmeal", "oats", "pancake", "pancakes",
        "waffle", "waffles", "egg", "eggs", "bacon", "yogurt",
        "bagel", "bagels", "croissant", "butter", "jam", "marmalade",
        "breakfast", "granola", "cream cheese",
    )
    objects = robot.objects()
    for _ in range(3):
        basket = next(obj for obj in objects if obj.category == "basket")
        bx, by, bz = basket.pos
        dx, dy, dz = basket.size
        pending = []
        for obj in objects:
            words = " " + "".join(
                c if c.isalnum() else " " for c in obj.description.lower()
            ) + " "
            if obj is basket or not any(f" {food} " in words for food in breakfast):
                continue
            x, y, z = obj.pos
            if not (abs(x - bx) < dx / 2 and abs(y - by) < dy / 2
                    and z - obj.size[2] / 2 < bz + dz / 2):
                pending.append(obj)
        if not pending:
            return
        for obj in sorted(pending, key=lambda obj: obj.size[2], reverse=True):
            robot.grasp(obj)
            robot.place_on(basket)
        objects = robot.objects()
