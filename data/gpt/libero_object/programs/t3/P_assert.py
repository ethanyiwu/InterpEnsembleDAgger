def program(robot):
    objects = robot.objects()
    baskets = [o for o in objects if o.category == "basket"]
    assert len(baskets) == 1, "Expected exactly one basket"
    basket = baskets[0]

    dairy = []
    for obj in objects:
        words = (obj.category + " " + obj.description).lower().replace("_", " ").split()
        if set(words) & {"milk", "butter", "cheese", "cream", "yogurt", "yoghurt"}:
            assert not set(words) & {
                "almond", "soy", "oat", "coconut", "peanut", "vegan", "nondairy"
            }, "Ambiguous dairy classification"
            assert obj is not basket
            dairy.append(obj)

    assert dairy, "No dairy products identified"
    for obj in dairy:
        robot.grasp(obj)
        robot.place_on(basket)
