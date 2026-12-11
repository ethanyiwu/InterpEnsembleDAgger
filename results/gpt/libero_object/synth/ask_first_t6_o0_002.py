def program(robot):
    objects = robot.objects()
    basket = next((obj for obj in objects if obj.category == "basket"), None)
    if basket is None:
        return

    breakfast = (
        "cereal", "oatmeal", "porridge", "granola", "muesli",
        "egg", "eggs", "bacon", "breakfast sausage", "bread", "toast",
        "bagel", "muffin", "croissant", "pancake", "waffle", "yogurt",
        "yoghurt", "milk", "coffee", "tea", "juice", "banana", "berries",
        "strawberry", "blueberry", "grapefruit", "butter", "jam",
        "marmalade", "honey", "maple syrup", "cream cheese", "chocolate pudding",
    )
    targets = []
    for obj in objects:
        if obj.category == "basket":
            continue
        name = " ".join("".join(
            c if c.isalnum() else " " for c in obj.description.lower()
        ).split())
        if obj.category == "cream_cheese" or any(
            f" {food} " in f" {name} " for food in breakfast
        ):
            targets.append(obj)

    for obj in sorted(targets, key=lambda obj: obj.size[2]):
        for _ in range(3):
            try:
                robot.grasp(obj)
            except PrimitiveError:
                continue
            robot.place_on(basket)
            break
