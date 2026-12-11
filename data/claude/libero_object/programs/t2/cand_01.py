def program(robot):
    keywords = ("milk", "cheese", "butter", "yogurt", "yoghurt", "cream", "dairy")
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    dairy = [o for o in objs
             if o is not basket and any(k in (o.description + " " + o.category).lower() for k in keywords)]
    for o in dairy:
        for _ in range(3):
            try:
                robot.grasp(o)
                break
            except PrimitiveError:
                continue
        else:
            continue
        robot.place_on(basket)
