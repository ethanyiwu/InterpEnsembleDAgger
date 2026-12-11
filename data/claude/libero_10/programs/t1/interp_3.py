def program(robot):
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket" or "basket" in o.description.lower())

    def dist(o):
        return math.hypot(o.pos[0] - basket.pos[0], o.pos[1] - basket.pos[1])

    def matches(o, term):
        t = term.replace(" ", "_")
        return term in o.description.lower() or t in o.category.lower()

    for term in ["cream cheese", "butter"]:
        cands = [o for o in objs if o is not basket and matches(o, term)]
        if not cands:
            continue
        target = min(cands, key=dist)
        robot.grasp(target)
        robot.place_on(basket)
