def program(robot):
    items = robot.objects()
    basket = next(o for o in items if o.category == "basket")
    soup = next(o for o in items
                if o.category == "can" and "alphabet" in o.description.lower())
    cheese = next(o for o in items if o.category == "cream_cheese")
    for item in (soup, cheese):
        robot.grasp(item)
        robot.place_on(basket)
