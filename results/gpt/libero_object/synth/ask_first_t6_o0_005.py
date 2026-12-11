def program(robot):
    objects = robot.objects()
    basket = next((obj for obj in objects if obj.category == "basket"), None)
    if basket is None:
        return

    for obj in objects:
        if obj.category != "carton":
            continue
        if not {"milk", "juice"}.intersection(obj.description.lower().split()):
            continue
        for _ in range(3):
            try:
                robot.grasp(obj)
            except PrimitiveError:
                continue
            robot.place_on(basket)
            break
