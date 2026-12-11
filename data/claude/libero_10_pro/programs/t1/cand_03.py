def program(robot):
    objs = robot.objects()

    def find(*keys):
        for o in objs:
            text = (o.description + " " + o.category).lower()
            if all(k in text for k in keys):
                return o
        return None

    basket = find("basket")
    targets = [find("cream", "cheese"), find("butter")]

    for t in targets:
        if t is None:
            continue
        for _ in range(3):
            try:
                robot.grasp(t)
                robot.place_on(basket)
                break
            except PrimitiveError:
                objs = robot.objects()
                basket = find("basket")
                t = next((o for o in objs if o.description == t.description), t)
