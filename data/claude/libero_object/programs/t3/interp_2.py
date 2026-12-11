def program(robot):
    dairy_cats = {"cream_cheese", "milk", "butter", "cheese", "yogurt", "yoghurt", "cream", "dairy"}
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    for o in objs:
        if o.category.lower() in dairy_cats:
            try:
                robot.grasp(o)
                robot.place_on(basket)
            except Exception:
                pass
