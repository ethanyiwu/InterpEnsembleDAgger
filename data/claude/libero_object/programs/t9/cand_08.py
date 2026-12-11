def program(robot):
    objs = robot.objects()
    baskets = [o for o in objs if "basket" in (o.category + " " + o.description).lower()]
    if not baskets:
        return
    basket = baskets[0]
    words = ("tomato", "ketchup", "marinara", "salsa")
    targets = [o for o in objs if o is not basket
               and any(w in o.description.lower().split() or w in o.category.lower() for w in words)]
    g = robot.gripper_pos()
    targets.sort(key=lambda o: math.dist(o.pos[:2], g[:2]))
    for o in targets:
        for _ in range(3):
            try:
                robot.grasp(o)
                robot.place_on(basket)
                break
            except Exception:
                pass
