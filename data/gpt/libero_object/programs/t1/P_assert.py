def program(robot):
    objects = robot.objects()
    baskets = [o for o in objects if o.category == "basket"]
    sauces = [o for o in objects if "sauce" in o.description.lower()]
    assert len(baskets) == 1, "Expected exactly one basket"
    assert sauces, "Expected at least one sauce"
    assert all(o is not baskets[0] for o in sauces)
    for sauce in sauces:
        robot.grasp(sauce)
        robot.place_on(baskets[0])
