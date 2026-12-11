def program(robot):
    def matches(o, key):
        text = (o.description + " " + o.category).lower().replace("_", " ")
        return key in text

    objs = robot.objects()
    baskets = [o for o in objs if o.category == "basket" or "basket" in o.description.lower()]
    basket = baskets[0]
    targets = [o for o in objs if o is not basket and (matches(o, "cream cheese") or matches(o, "butter"))]

    for o in targets:
        for _ in range(3):
            try:
                robot.grasp(o)
                break
            except PrimitiveError:
                continue
        else:
            continue
        robot.place_on(basket)
