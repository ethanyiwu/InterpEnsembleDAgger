def program(robot):
    objects = robot.objects()
    baskets = [o for o in objects if o.category == "basket"]
    products = [o for o in objects
                if "tomato" in o.description.lower() and o.category != "basket"]
    assert len(baskets) == 1, "Expected exactly one basket"
    assert products, "Expected at least one tomato product"
    for product in products:
        robot.grasp(product)
        robot.place_on(baskets[0])
