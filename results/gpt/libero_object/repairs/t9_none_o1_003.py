def program(robot):
    for _ in range(3):
        objects = robot.objects()
        basket = next(obj for obj in objects if obj.category == "basket")
        bx, by, bz = basket.pos
        width, depth, height = basket.size
        pending = []

        for obj in objects:
            if obj is basket or not any(
                name in obj.description.lower()
                for name in ("tomato", "ketchup", "marinara")
            ):
                continue
            x, y, z = obj.pos
            if (
                abs(x - bx) > width / 2
                or abs(y - by) > depth / 2
                or z - obj.size[2] / 2 >= bz + height / 2
            ):
                pending.append(obj)

        if not pending:
            return

        for obj in sorted(pending, key=lambda obj: obj.size[2]):
            try:
                robot.grasp(obj)
            except PrimitiveError:
                continue
            robot.place_on(basket)
