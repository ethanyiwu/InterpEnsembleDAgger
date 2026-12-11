def program(robot):
    objs = robot.objects()

    def find(*keys):
        for o in objs:
            d = o.description.lower()
            if all(k in d for k in keys):
                return o
        return None

    basket = next((o for o in objs if o.category == "basket"), None) or find("basket")
    for keys in (("alphabet", "soup"), ("tomato", "sauce")):
        item = find(*keys)
        if item is None:
            continue
        for _ in range(3):
            try:
                robot.grasp(item)
                break
            except PrimitiveError:
                pass
        else:
            continue
        robot.place_on(basket)
