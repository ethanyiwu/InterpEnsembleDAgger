def program(robot):
    items = robot.objects()
    basket = next(item for item in items if item.category == "basket")
    foods = set(
        "cereal milk coffee tea bread toast oatmeal oat pancake waffle "
        "egg bacon yogurt bagel croissant butter jam marmalade breakfast granola".split()
    )
    for item in items:
        if item is basket:
            continue
        words = set(item.description.lower().replace("-", " ").split())
        singulars = {word.rstrip("s") for word in words}
        juice = "juice" in words and bool(words & {"orange", "apple"})
        if (words | singulars) & foods or juice:
            robot.grasp(item)
            robot.place_on(basket)
