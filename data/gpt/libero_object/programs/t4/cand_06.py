def program(robot):
    objects = robot.objects()
    basket = next(o for o in objects if o.category == "basket")
    chilled = {"milk", "cheese", "butter", "juice", "yogurt", "yoghurt", "eggs"}
    for obj in objects:
        words = set((obj.category + " " + obj.description).lower()
                    .replace("_", " ").replace("-", " ").split())
        if obj is basket or not words.intersection(chilled):
            continue
        for attempt in range(3):
            try:
                robot.grasp(obj)
            except PrimitiveError:
                continue
            robot.place_on(basket)
            break
