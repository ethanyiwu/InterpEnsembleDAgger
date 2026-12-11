def program(robot):
    objs = robot.objects()
    vol = lambda o: o.size[0] * o.size[1] * o.size[2]

    baskets = [o for o in objs if o.category == "basket"]
    basket = baskets[0] if baskets else max(objs, key=vol)

    def match(o, words):
        text = (o.category + " " + o.description).lower().replace("_", " ")
        return all(w in text for w in words)

    wanted = [("alphabet", "soup"), ("cream", "cheese")]
    for words in wanted:
        cands = [o for o in objs if o is not basket and match(o, words)]
        if not cands:
            continue
        obj = min(cands, key=lambda o: math.dist(o.pos[:2], robot.gripper_pos()[:2]))
        for _ in range(3):
            try:
                robot.grasp(obj)
                robot.place_on(basket)
                break
            except Exception:
                continue
