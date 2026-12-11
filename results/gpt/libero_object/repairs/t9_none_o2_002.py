def program(robot):
    objects = robot.objects()
    basket = next(obj for obj in objects if obj.category == "basket")
    tomato_products = (
        "tomato", "ketchup", "marinara", "bbq sauce", "barbecue sauce", "alphabet soup"
    )

    for obj in objects:
        if obj is not basket and any(
            name in obj.description.lower() for name in tomato_products
        ):
            robot.grasp(obj)
            robot.place_on(basket)
