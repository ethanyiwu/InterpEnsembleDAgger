def program(robot):
    objects = robot.objects()
    basket = next((obj for obj in objects if obj.category == "basket"), None)
    if basket is None:
        return

    foods = set(
        ("cereal oatmeal porridge granola muesli egg eggs bacon bread toast "
         "bagel muffin croissant pancake waffle yogurt yoghurt milk coffee "
         "tea juice banana berries strawberry blueberry grapefruit butter "
         "jam marmalade honey").split()
    )
    items = []
    for obj in objects:
        words = "".join(
            char if char.isalnum() else " " for char in obj.description.lower()
        ).split()
        description = " " + " ".join(words) + " "
        if obj.category != "basket" and (
            foods.intersection(words)
            or " breakfast sausage " in description
            or " maple syrup " in description
        ):
            items.append(obj)

    for obj in sorted(items, key=lambda obj: obj.size[2], reverse=True):
        for _ in range(3):
            try:
                robot.grasp(obj)
                break
            except PrimitiveError:
                continue
        else:
            continue
        robot.place_on(basket)
