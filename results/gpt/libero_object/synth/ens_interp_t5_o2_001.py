def program(robot):
    objects = robot.objects()
    basket = next((obj for obj in objects if obj.category == "basket"), None)
    if basket is None:
        return

    fridge_items = ("milk", "cheese", "butter", "juice", "yogurt", "yoghurt",
                    "eggs", "ketchup", "salad dressing")
    for obj in sorted(objects, key=lambda obj: (obj.pos[1], obj.pos[0])):
        name = " " + (obj.category + " " + obj.description).lower() + " "
        if obj is basket or " peanut butter " in name:
            continue
        if not any(" " + item + " " in name for item in fridge_items):
            continue
        for _ in range(3):
            try:
                robot.grasp(obj)
            except PrimitiveError:
                continue
            robot.place_on(basket)
            break
