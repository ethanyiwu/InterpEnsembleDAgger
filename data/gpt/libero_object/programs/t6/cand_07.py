def program(robot):
    objects = robot.objects()
    basket = next(o for o in objects if o.category == "basket")
    foods = set(
        "cereal milk coffee tea bread toast oatmeal oats pancake pancakes "
        "waffle waffles egg eggs bacon yogurt yoghurt bagel bagels croissant "
        "croissants butter jam marmalade breakfast granola".split()
    )
    for obj in objects:
        words = {
            word.strip(".,;:()")
            for word in obj.description.lower().replace("-", " ").split()
        }
        juice = "juice" in words and bool(
            words & {"orange", "apple", "grapefruit"}
        )
        if obj is not basket and (words & foods or juice):
            robot.grasp(obj)
            robot.place_on(basket)
