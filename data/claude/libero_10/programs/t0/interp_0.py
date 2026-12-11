def program(robot):
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    for name in ["alphabet soup", "tomato sauce"]:
        target = next(o for o in objs if name in o.description.lower())
        robot.grasp(target)
        robot.place_on(basket)
