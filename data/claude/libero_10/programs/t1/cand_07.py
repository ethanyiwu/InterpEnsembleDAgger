def program(robot):
    objs = robot.objects()

    def norm(o):
        return (o.category + " " + o.description).lower().replace("_", " ")

    baskets = [o for o in objs if o.category.lower() == "basket"] or \
              [o for o in objs if "basket" in norm(o)]
    if not baskets:
        return
    basket = baskets[0]

    def closest_match(word_sets):
        cands = [o for o in objs if o is not basket and
                 any(all(w in norm(o) for w in ws) for ws in word_sets)]
        if not cands:
            return None
        gx, gy, _ = robot.gripper_pos()
        return min(cands, key=lambda o: math.hypot(o.pos[0] - gx, o.pos[1] - gy))

    cheese = closest_match([("cream", "cheese"), ("cheese",)])
    butter = closest_match([("butter",)])

    for item in (butter, cheese):
        if item is None:
            continue
        for attempt in range(3):
            try:
                robot.grasp(item)
            except Exception:
                continue
            robot.place_on(basket)
            break
