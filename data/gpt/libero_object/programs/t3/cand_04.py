def program(robot):
    objects = robot.objects()
    basket = next(o for o in objects if o.category == "basket")
    for obj in objects:
        text = (obj.category + " " + obj.description).lower().replace("_", " ")
        dairy = any(word in text for word in
                    ("milk", "cheese", "butter", "yogurt", "yoghurt", "cream"))
        if obj is not basket and dairy:
            robot.grasp(obj)
            robot.place_on(basket)
