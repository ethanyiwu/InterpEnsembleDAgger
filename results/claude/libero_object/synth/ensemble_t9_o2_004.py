def program(robot):
    keys = ("tomato", "ketchup", "bbq", "barbecue", "alphabet soup",
            "marinara", "salsa", "pasta sauce")
    basket = next(o for o in robot.objects() if o.category == "basket")
    targets = [o for o in robot.objects()
               if o.category != "basket" and any(k in o.description.lower() for k in keys)]
    for o in targets:
        for _ in range(3):
            try:
                robot.grasp(o)
                robot.place_on(basket)
                break
            except PrimitiveError:
                continue
