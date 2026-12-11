def program(robot):
    objects = robot.objects()
    basket = next(obj for obj in objects if obj.category.lower() == "basket")
    refrigerated = {"milk", "cheese", "butter", "juice", "yogurt", "yoghurt", "egg", "eggs"}

    for obj in objects:
        words = set(
            (obj.category + " " + obj.description).lower()
            .replace("_", " ").replace("-", " ").split()
        )
        if obj is basket or not words.intersection(refrigerated):
            continue
        for attempt in range(3):
            try:
                robot.grasp(obj)
            except PrimitiveError:
                continue
            robot.place_on(basket)
            break
