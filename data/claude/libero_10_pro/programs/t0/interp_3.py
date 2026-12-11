def program(robot):
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")

    def nearest(*keys):
        cands = [o for o in objs if all(k in o.description.lower() for k in keys)]
        return min(cands, key=lambda o: math.hypot(o.pos[0], o.pos[1]))

    for keys in (("alphabet", "soup"), ("tomato", "sauce")):
        target = nearest(*keys)
        robot.grasp(target)
        robot.place_on(basket)
