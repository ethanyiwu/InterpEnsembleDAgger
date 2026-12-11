def program(robot):
    objects = robot.objects()
    basket = next(obj for obj in objects if obj.category == "basket")
    products = [
        obj for obj in objects
        if obj is not basket and any(
            name in obj.description.lower()
            for name in ("tomato", "ketchup", "marinara")
        )
    ]
    for obj in sorted(products, key=lambda obj: obj.size[2]):
        robot.grasp(obj)
        robot.place_on(basket)
