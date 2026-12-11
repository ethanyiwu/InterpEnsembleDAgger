def program(robot):
    objects = robot.objects()
    basket = next(o for o in objects if o.category == "basket")
    breakfast_words = set(
        "cereal milk coffee tea bread toast oatmeal oats pancake pancakes "
        "waffle waffles egg eggs bacon yogurt bagel bagels croissant butter "
        "jam marmalade breakfast granola".split()
    )
    for obj in objects:
        if obj is basket:
            continue
        words = {
            w.strip(".,;:()")
            for w in obj.description.lower().replace("-", " ").split()
        }
        if words & breakfast_words or (
            "juice" in words and words & {"orange", "apple"}
        ):
            robot.grasp(obj)
            robot.place_on(basket)
