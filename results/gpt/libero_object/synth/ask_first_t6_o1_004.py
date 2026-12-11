def program(robot):
    objects = robot.objects()
    basket = next((obj for obj in objects if obj.category == "basket"), None)
    if basket is None:
        return

    breakfast = {
        "milk", "juice", "cereal", "oatmeal", "porridge", "granola",
        "muesli", "egg", "eggs", "bacon", "toast", "bagel", "bagels",
        "muffin", "muffins", "croissant", "croissants", "pancake",
        "pancakes", "waffle", "waffles", "yogurt", "yoghurt",
    }
    for obj in sorted(objects, key=lambda obj: obj.description.lower()):
        if obj.category == "basket":
            continue
        name = "".join(c if c.isalnum() else " " for c in obj.description.lower())
        if breakfast.isdisjoint(name.split()):
            continue
        for _ in range(3):
            try:
                robot.grasp(obj)
            except PrimitiveError:
                continue
            robot.place_on(basket)
            break
