def program(robot):
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    cans = [o for o in objs if o.category == "can" or "can" in o.description.split()]
    for can in cans:
        for _ in range(3):
            try:
                robot.grasp(can)
                robot.place_on(basket)
                break
            except PrimitiveError:
                can = next((o for o in robot.objects() if o.description == can.description), can)
