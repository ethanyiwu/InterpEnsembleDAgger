def program(robot):
    def scene():
        objects = robot.objects()
        basket = next(obj for obj in objects if obj.category == "basket")
        products = [
            obj for obj in objects
            if obj.category != "basket" and any(
                name in obj.description.lower()
                for name in ("tomato", "ketchup", "marinara")
            )
        ]
        return basket, products

    basket, products = scene()
    pickup_spots = {}
    for obj in sorted(products, key=lambda obj: obj.size[2]):
        pickup_spots.setdefault(obj.description, []).append(obj.pos[:2])
        robot.grasp(obj)
        robot.place_on(basket)

    basket, products = scene()
    x, y, z = basket.pos
    dx, dy, dz = basket.size
    if all(
        abs(obj.pos[0] - x) < dx / 2
        and abs(obj.pos[1] - y) < dy / 2
        and obj.pos[2] - obj.size[2] / 2 < z + dz / 2
        for obj in products
    ):
        return

    for obj in sorted(products, key=lambda obj: obj.pos[2] + obj.size[2] / 2, reverse=True):
        robot.grasp(obj)
        robot.place_at(*pickup_spots[obj.description].pop())

    basket, products = scene()
    for obj in sorted(products, key=lambda obj: obj.size[2], reverse=True):
        robot.grasp(obj)
        robot.place_on(basket)
