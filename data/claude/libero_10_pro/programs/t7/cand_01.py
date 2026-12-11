def program(robot):
    objs = robot.objects()

    def find(*keys):
        for o in objs:
            d = o.description.lower()
            if all(k in d for k in keys):
                return o
        return None

    basket = next((o for o in objs if o.category == "basket"), None) or find("basket")
    soup = find("alphabet") or find("soup")
    cheese = find("cream", "cheese") or next((o for o in objs if o.category == "cream_cheese"), None)

    for target in (soup, cheese):
        if target is None:
            continue
        for _ in range(3):
            try:
                robot.grasp(target)
                robot.place_on(basket)
                break
            except PrimitiveError:
                continue
