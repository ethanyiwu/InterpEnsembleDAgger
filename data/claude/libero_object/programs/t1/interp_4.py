def program(robot):
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    sauce_words = ("sauce", "ketchup", "bbq", "dressing", "salsa", "mayo")
    sauces = [o for o in objs if any(w in o.description.lower() for w in sauce_words)]
    if len(sauces) == 1:
        s = sauces[0]
        like = [o for o in objs if o is not s and o.category != "basket"
                and ("soup" in o.description.lower() or o.category == s.category)]
        if like:
            sauces.append(min(like, key=lambda o: math.dist(o.pos, s.pos)))
    for o in sauces:
        try:
            robot.grasp(o)
            robot.place_on(basket)
        except PrimitiveError:
            pass
