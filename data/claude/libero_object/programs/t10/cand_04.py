def program(robot):
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    cans = [o for o in objs if o.category == "can" or "can" in o.description.split()]
    for can in cans:
        for _ in range(3):
            try:
                robot.grasp(can)
                break
            except PrimitiveError:
                continue
        else:
            continue
        robot.place_on(basket)
