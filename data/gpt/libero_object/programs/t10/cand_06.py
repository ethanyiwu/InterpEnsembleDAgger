def program(robot):
    objects = robot.objects()
    basket = next(o for o in objects if "basket" in o.description.lower())
    cans = [o for o in objects
            if "can" in o.description.lower().split() or o.category == "can"]
    for can in cans:
        robot.grasp(can)
        robot.place_on(basket)
