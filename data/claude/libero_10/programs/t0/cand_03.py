def program(robot):
    def find(name):
        objs = robot.objects()
        for o in objs:
            if name in o.description.lower():
                return o
        return None

    for name in ["alphabet soup", "tomato sauce"]:
        for attempt in range(3):
            obj = find(name)
            basket = find("basket")
            try:
                robot.grasp(obj)
                robot.place_on(basket)
                break
            except PrimitiveError:
                continue
