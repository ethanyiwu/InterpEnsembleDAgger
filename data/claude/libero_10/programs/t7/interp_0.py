def program(robot):
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")

    def find(key):
        return next(o for o in objs if key in o.description.lower())

    for key in ["alphabet soup", "cream cheese box"]:
        target = find(key)
        for _ in range(3):
            try:
                robot.grasp(target)
                break
            except PrimitiveError:
                continue
        robot.place_on(basket)
