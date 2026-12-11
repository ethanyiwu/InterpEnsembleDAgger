def program(robot):
    objects = robot.objects()
    basket = next((obj for obj in objects if obj.category == "basket"), None)
    if basket is None:
        return

    names = ("alphabet soup", "bbq sauce", "barbecue sauce",
             "ketchup", "marinara", "tomato")
    for obj in sorted(objects, key=lambda obj: (obj.description.lower(), obj.pos)):
        if obj.category != "basket" and any(name in obj.description.lower() for name in names):
            robot.grasp(obj)
            robot.place_on(basket)
