def program(robot):
    objects = robot.objects()
    basket = next(obj for obj in objects if obj.category == "basket")
    tomato_products = (
        "tomato", "ketchup", "bbq sauce", "barbecue sauce", "barbeque sauce",
        "salsa", "marinara", "bolognese", "alphabet soup", "vegetable soup",
        "minestrone", "gazpacho", "pizza", "lasagna", "ravioli", "spaghetti",
        "chili", "ratatouille",
    )
    for obj in objects:
        if obj.category != "basket" and any(
            product in obj.description.lower() for product in tomato_products
        ):
            robot.grasp(obj)
            robot.place_on(basket)
