def program(robot):
    objects = robot.objects()
    basket = next(o for o in objects if o.category == "basket")
    for obj in objects:
        name = (obj.category + " " + obj.description).lower().replace("_", " ")
        if any(food in name for food in
               ("cream cheese", "butter", "milk", "orange juice")):
            robot.grasp(obj)
            robot.place_on(basket)
