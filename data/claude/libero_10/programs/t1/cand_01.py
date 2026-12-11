def program(robot):
    objs = robot.objects()

    def find(pred):
        for o in objs:
            if pred(o):
                return o
        return None

    basket = find(lambda o: o.category == "basket" or "basket" in o.description.lower())
    cream = find(lambda o: "cream cheese" in o.description.lower() or o.category == "cream_cheese")
    butter = find(lambda o: "butter" in o.description.lower() or o.category == "butter")

    for target in (cream, butter):
        if target is None:
            continue
        for _ in range(3):
            try:
                robot.grasp(target)
                robot.place_on(basket)
                break
            except PrimitiveError:
                pass
