def program(robot):
    objs = robot.objects()

    def find(*keys):
        for k in keys:
            for o in objs:
                if k in o.description.lower() or k in o.category.lower():
                    return o
        return None

    basket = find("basket")
    targets = [find("cream cheese", "cream_cheese"), find("butter")]

    for t in targets:
        if t is None:
            continue
        for _ in range(3):
            try:
                robot.grasp(t)
                robot.place_on(basket)
                break
            except PrimitiveError:
                continue
