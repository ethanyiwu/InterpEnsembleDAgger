def program(robot):
    objects = robot.objects()
    baskets = [o for o in objects if o.category == "basket"]
    assert len(baskets) == 1, "Expected exactly one basket"
    basket = baskets[0]

    fridge = {"cream cheese box", "butter box",
              "milk carton", "orange juice carton"}
    pantry = {"alphabet soup can", "tomato sauce can"}

    items = [o for o in objects if o is not basket]
    names = [o.description.strip().lower() for o in items]
    assert all(n in fridge | pantry for n in names), "Unrecognized item"

    targets = [o for o, n in zip(items, names) if n in fridge]
    assert targets, "No recognized refrigerated items"
    for obj in targets:
        robot.grasp(obj)
        robot.place_on(basket)
