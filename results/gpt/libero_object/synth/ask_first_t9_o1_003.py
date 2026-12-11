def program(robot):
    objects = robot.objects()
    basket = next((obj for obj in objects if obj.category == "basket"), None)
    if basket is None:
        return

    products = [
        obj for obj in objects
        if obj is not basket and any(
            word in obj.description.lower()
            for word in ("tomato", "ketchup", "marinara")
        )
    ]
    for obj in sorted(products, key=lambda obj: obj.size[2]):
        robot.grasp(obj)
        robot.place_on(basket)
