def program(robot):
    objects = robot.objects()
    baskets = [o for o in objects if o.category == "basket"]
    soup = [o for o in objects if "alphabet soup" in o.description.lower()]
    sauce = [o for o in objects if "tomato sauce" in o.description.lower()]
    assert len(baskets) == len(soup) == len(sauce) == 1
    basket, soup, sauce = baskets[0], soup[0], sauce[0]
    assert soup is not sauce and soup is not basket and sauce is not basket
    for obj in (soup, sauce):
        robot.grasp(obj)
        robot.place_on(basket)
