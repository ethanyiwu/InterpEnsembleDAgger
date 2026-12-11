def program(robot):
    objs = robot.objects()
    basket = min((o for o in objs if "basket" in (o.category + " " + o.description).lower()),
                 key=lambda o: o.size[0] * o.size[1])
    sauce_words = {"sauce", "ketchup", "dressing", "mayo", "mayonnaise", "mustard", "bbq", "barbecue"}
    for o in objs:
        if o is basket:
            continue
        words = set(o.description.lower().replace("-", " ").split()) | {o.category.lower()}
        if not words & sauce_words:
            continue
        for _ in range(3):
            try:
                robot.grasp(o)
            except PrimitiveError:
                continue
            robot.place_on(basket)
            break
