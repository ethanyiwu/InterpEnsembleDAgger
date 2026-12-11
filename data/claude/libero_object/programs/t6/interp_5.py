def program(robot):
    keywords = ["orange juice", "milk", "cereal", "butter", "cream cheese", "yogurt",
                "bread", "bagel", "coffee", "tea", "jam", "jelly", "egg", "pancake",
                "waffle", "syrup", "oatmeal", "granola", "toast", "croissant", "muffin"]
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    items = [o for o in objs if o.category != "basket"
             and any(k in o.description.lower() for k in keywords)]
    if not items:
        return
    target = min(items, key=lambda o: math.dist(o.pos, basket.pos))
    robot.grasp(target)
    robot.place_on(basket)
