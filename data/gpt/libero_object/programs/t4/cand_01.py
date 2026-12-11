def program(robot):
    objects = robot.objects()
    basket = next(o for o in objects if o.category == "basket")
    for obj in objects:
        if any(word in obj.description.lower() for word in
               ("milk", "juice", "butter", "cheese", "yogurt", "yoghurt", "egg")):
            robot.grasp(obj)
            robot.place_on(basket)
