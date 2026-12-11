def program(robot):
    objs = robot.objects()

    def find(*keys):
        for o in objs:
            if all(k in o.description.lower() for k in keys):
                return o
        raise RuntimeError("object not found: " + " ".join(keys))

    basket = next(o for o in objs if o.category == "basket")
    targets = [find("alphabet", "soup"), find("tomato", "sauce")]

    for t in targets:
        for _ in range(3):
            try:
                robot.grasp(t)
                break
            except Exception:
                continue
        robot.place_on(basket)
