def program(robot):
    objects = robot.objects()
    basket = next(o for o in objects if o.category == "basket")
    tomato_foods = (
        "tomato", "ketchup", "salsa", "marinara", "bolognese",
        "alphabet soup", "vegetable soup", "minestrone", "gazpacho",
        "pizza", "lasagna", "ravioli", "spaghetti", "chili",
        "ratatouille",
    )
    for obj in objects:
        if obj is not basket and any(
            name in obj.description.lower() for name in tomato_foods
        ):
            robot.grasp(obj)
            robot.place_on(basket)
