def program(robot):
    objects = robot.objects()
    basket = next(o for o in objects if o.category == "basket")
    refrigerated = {"milk", "cheese", "butter", "juice",
                    "yogurt", "yoghurt", "egg", "eggs"}

    for obj in objects:
        words = set((obj.description + " " + obj.category)
                    .lower().replace("_", " ").replace("-", " ").split())
        if obj is basket or not words.intersection(refrigerated):
            continue
        for _ in range(3):
            try:
                robot.grasp(obj)
            except PrimitiveError:
                continue
            robot.place_on(basket)
            break
