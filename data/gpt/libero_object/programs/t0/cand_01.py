def program(robot):
    objects = robot.objects()
    basket = next(o for o in objects if o.category == "basket")
    for obj in objects:
        description = obj.description.lower()
        if obj is not basket and any(
            name in description
            for name in ("sauce", "ketchup", "mustard", "mayonnaise", "salsa")
        ):
            robot.grasp(obj)
            robot.place_on(basket)
