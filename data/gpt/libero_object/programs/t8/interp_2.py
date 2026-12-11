def program(robot):
    objects = robot.objects()
    basket = next(obj for obj in objects if obj.category == "basket")
    for obj in objects:
        name = (obj.category + " " + obj.description).lower()
        if obj is not basket and any(s in name for s in ("tomato", "ketchup", "marinara", "passata")):
            robot.grasp(obj)
            robot.place_on(basket)
