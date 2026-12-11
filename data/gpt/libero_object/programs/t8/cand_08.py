def program(robot):
    items = robot.objects()
    basket = next(item for item in items if item.category.lower() == "basket")
    for item in items:
        words = set((item.category + " " + item.description).lower().replace("-", " ").split())
        if item is not basket and words & {"tomato", "tomatoes", "ketchup", "marinara"}:
            robot.grasp(item)
            robot.place_on(basket)
