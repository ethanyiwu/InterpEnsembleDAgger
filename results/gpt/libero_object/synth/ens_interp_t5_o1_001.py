def program(robot):
    objects = robot.objects()
    basket = next((obj for obj in objects if obj.category == "basket"), None)
    if basket is None:
        return

    fridge_items = (
        "butter", "cheese", "milk", "juice", "yogurt", "yoghurt",
        "eggs", "ketchup", "salad dressing",
    )
    for obj in sorted(objects, key=lambda obj: (obj.description.lower(), obj.pos)):
        name = f" {obj.category} {obj.description} ".lower().replace("_", " ")
        if obj.category == "basket" or not any(f" {item} " in name for item in fridge_items):
            continue
        for _ in range(3):
            try:
                robot.grasp(obj)
            except PrimitiveError:
                continue
            robot.place_on(basket)
            break
