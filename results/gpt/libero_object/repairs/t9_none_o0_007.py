def program(robot):
    names = ("tomato", "ketchup", "marinara", "bbq sauce", "barbecue sauce")
    for _ in range(4):
        objects = robot.objects()
        basket = next(obj for obj in objects if obj.category == "basket")
        x, y, z = basket.pos
        dx, dy, dz = basket.size

        pending = [
            obj for obj in objects
            if obj is not basket
            and any(name in obj.description.lower() for name in names)
            and not (
                abs(obj.pos[0] - x) < dx / 2
                and abs(obj.pos[1] - y) < dy / 2
                and z - dz / 2 <= obj.pos[2] < z + dz / 2
            )
        ]
        if not pending:
            return
        for obj in sorted(pending, key=lambda obj: obj.size[2]):
            robot.grasp(obj)
            robot.place_on(basket)
