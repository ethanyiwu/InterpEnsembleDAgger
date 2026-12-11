def program(robot):
    for _ in range(3):
        objects = robot.objects()
        basket = next(obj for obj in objects if obj.category == "basket")
        pending = [
            obj for obj in objects
            if obj is not basket
            and any(word in obj.description.lower()
                    for word in ("tomato", "ketchup", "marinara"))
            and not all(abs(p - b) < size / 2
                        for p, b, size in zip(obj.pos, basket.pos, basket.size))
        ]
        if not pending:
            return
        for obj in sorted(pending, key=lambda obj: obj.size[2]):
            robot.grasp(obj)
            robot.place_on(basket)
