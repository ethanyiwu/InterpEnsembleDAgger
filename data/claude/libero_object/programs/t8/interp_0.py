def program(robot):
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    for o in objs:
        if "tomato" in o.description.lower():
            robot.grasp(o)
            robot.place_on(basket)
