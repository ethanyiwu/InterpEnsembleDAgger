def program(robot):
    objects = robot.objects()
    basket = next(obj for obj in objects if obj.category == "basket")
    tomato_products = (
        "tomato", "ketchup", "catsup", "marinara", "passata",
        "bbq sauce", "barbecue sauce", "pizza sauce",
    )
    for obj in objects:
        description = obj.description.lower()
        if obj is not basket and any(name in description for name in tomato_products):
            robot.grasp(obj)
            robot.place_on(basket)
