def program(robot):
    objs = robot.objects()

    def find(*keys):
        for o in objs:
            d = o.description.lower()
            if all(k in d for k in keys):
                return o
        return None

    basket = next((o for o in objs if o.category == "basket"), None) or find("basket")
    targets = [find("alphabet", "soup"), find("tomato", "sauce")]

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
