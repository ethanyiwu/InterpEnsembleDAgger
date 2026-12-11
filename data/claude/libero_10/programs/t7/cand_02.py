def program(robot):
    def find(pred):
        for o in robot.objects():
            if pred(o):
                return o
        return None

    def basket():
        return find(lambda o: o.category == "basket" or "basket" in o.description.lower())

    targets = [
        lambda o: "alphabet" in o.description.lower(),
        lambda o: "cream cheese" in o.description.lower() or o.category == "cream_cheese",
    ]

    for pred in targets:
        for attempt in range(3):
            obj = find(pred)
            b = basket()
            if obj is None or b is None:
                break
            try:
                robot.grasp(obj)
                robot.place_on(b)
                break
            except PrimitiveError:
                continue
