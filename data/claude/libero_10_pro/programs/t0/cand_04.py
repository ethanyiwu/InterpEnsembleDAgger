def program(robot):
    def find(keyword, category=None):
        for o in robot.objects():
            if keyword in o.description.lower() and (category is None or o.category == category):
                return o
        for o in robot.objects():
            if category is not None and o.category == category:
                return o
        return None

    basket = find("basket", "basket")
    for name in ["alphabet soup", "tomato sauce"]:
        for attempt in range(3):
            obj = find(name)
            if obj is None:
                break
            try:
                robot.grasp(obj)
                robot.place_on(basket)
                break
            except PrimitiveError:
                basket = find("basket", "basket")
