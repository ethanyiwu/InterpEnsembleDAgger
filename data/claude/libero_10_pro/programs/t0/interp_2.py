def program(robot):
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")

    def dist(o):
        return math.dist(o.pos, basket.pos)

    for name in ["alphabet soup", "tomato sauce"]:
        matches = [o for o in objs if name in o.description.lower()]
        if not matches:
            continue
        target = min(matches, key=dist)
        robot.grasp(target)
        robot.place_on(basket)
