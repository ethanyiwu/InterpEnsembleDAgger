def program(robot):
    objs = robot.objects()

    def find(*keys):
        for o in objs:
            text = (o.description + " " + o.category).lower().replace("_", " ")
            if any(k in text for k in keys):
                return o
        return None

    basket = find("basket")
    targets = [find("cream cheese"), find("butter")]

    for obj in targets:
        if obj is None or basket is None:
            continue
        for _ in range(3):
            try:
                robot.grasp(obj)
                break
            except PrimitiveError:
                continue
        else:
            continue
        robot.place_on(basket)
