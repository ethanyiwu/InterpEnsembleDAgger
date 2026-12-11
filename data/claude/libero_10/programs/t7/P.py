def program(robot):
    objs = robot.objects()

    def find(*keys, cat=None):
        for o in objs:
            d = o.description.lower()
            if (cat and o.category == cat) or any(k in d for k in keys):
                return o
        return None

    basket = find("basket", cat="basket")
    targets = [find("alphabet soup"), find("cream cheese", cat="cream_cheese")]

    for t in targets:
        if t is None:
            continue
        for _ in range(3):
            try:
                robot.grasp(t)
                break
            except PrimitiveError:
                continue
        else:
            continue
        robot.place_on(basket)
