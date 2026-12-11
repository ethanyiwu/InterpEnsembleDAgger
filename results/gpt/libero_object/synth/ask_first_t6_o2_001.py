def program(robot):
    objects = robot.objects()
    basket = next((obj for obj in objects if obj.category == "basket"), None)
    if basket is None:
        return

    foods = set(
        ("breakfast cereal oatmeal porridge granola muesli egg bacon bread "
         "toast bagel muffin croissant pancake waffle yogurt yoghurt milk "
         "coffee tea juice banana berries strawberry blueberry grapefruit "
         "jam marmalade honey").split()
    )
    for obj in objects:
        words = "".join(c if c.isalnum() else " " for c in obj.description.lower()).split()
        if obj.category == "basket":
            continue
        if not (any(word.rstrip("s") in foods for word in words)
                or "berries" in words or "maple syrup" in " ".join(words)):
            continue
        for _ in range(3):
            try:
                robot.grasp(obj)
                break
            except PrimitiveError:
                pass
        else:
            continue
        robot.place_on(basket)
