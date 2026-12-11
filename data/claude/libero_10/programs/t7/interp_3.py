def program(robot):
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket" or "basket" in o.description)

    def dist(o):
        return math.dist(o.pos, basket.pos)

    def find(keys):
        cands = [o for o in objs if o is not basket and all(k in o.description.lower() for k in keys)]
        return min(cands, key=dist) if cands else None

    for keys in (["alphabet", "soup"], ["cream", "cheese"]):
        target = find(keys)
        if target is None:
            continue
        try:
            robot.grasp(target)
        except PrimitiveError:
            robot.grasp(target)
        robot.place_on(basket)
