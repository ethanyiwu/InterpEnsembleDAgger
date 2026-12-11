def program(robot):
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    cream = next(o for o in objs if o.category == "cream_cheese")
    butter = next((o for o in objs if "butter" in o.category), None)
    if butter is None:
        butter = next(o for o in objs if "butter" in o.description)
    for obj in (cream, butter):
        robot.grasp(obj)
        robot.place_on(basket)
