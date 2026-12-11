def program(robot):
    objects = robot.objects()
    basket = next(obj for obj in objects if obj.category == "basket")
    foods = set("""
        cereal milk coffee tea bread toast oatmeal oats pancakes pancake
        waffles waffle eggs egg bacon yogurt bagels bagel croissant butter
        jam marmalade breakfast granola
    """.split())
    for obj in objects:
        words = set("".join(c if c.isalnum() else " "
                            for c in obj.description.lower()).split())
        juice = "juice" in words and bool(words & {"orange", "apple"})
        if obj is not basket and (words & foods or juice):
            robot.grasp(obj)
            robot.place_on(basket)
