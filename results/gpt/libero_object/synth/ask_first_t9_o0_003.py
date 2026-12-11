def program(robot):
    objects = robot.objects()
    basket = next(obj for obj in objects if obj.category == "basket")
    tomato_foods = (
        "tomato", "ketchup", "bbq sauce", "barbecue sauce", "salsa",
        "marinara", "bolognese", "alphabet soup", "vegetable soup",
        "minestrone", "gazpacho", "pizza", "lasagna", "ravioli",
        "spaghetti", "chili", "ratatouille",
    )
    for obj in sorted(objects, key=lambda obj: obj.description.lower()):
        if obj is not basket and any(
            food in obj.description.lower() for food in tomato_foods
        ):
            robot.grasp(obj)
            robot.place_on(basket)
