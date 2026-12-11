def program(robot):
    objects = robot.objects()
    basket = next(o for o in objects if o.category == "basket")
    for obj in objects:
        desc = obj.description.lower()
        if "alphabet soup" in desc or (
            "cream cheese" in desc
            and ("box" in desc or obj.category == "cream_cheese")
        ):
            robot.grasp(obj)
            robot.place_on(basket)
