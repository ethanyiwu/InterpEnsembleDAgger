def program(robot):
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    for key in ("cream cheese", "butter"):
        target = next(o for o in objs if key in o.description)
        robot.grasp(target)
        robot.place_on(basket)
