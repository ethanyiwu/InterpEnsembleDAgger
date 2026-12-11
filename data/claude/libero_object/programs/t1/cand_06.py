def program(robot):
    objs = robot.objects()
    basket = min((o for o in objs if o.category == "basket"),
                 key=lambda b: b.size[0] * b.size[1])
    words = {"sauce", "sauces", "ketchup", "mustard", "dressing", "salsa", "bbq"}
    sauces = [o for o in objs
              if o.category != "basket"
              and words & set(o.description.lower().replace("-", " ").split())]
    sauces.sort(key=lambda o: math.dist(o.pos[:2], robot.gripper_pos()[:2]))
    for s in sauces:
        for _ in range(3):
            try:
                robot.grasp(s)
            except PrimitiveError:
                continue
            robot.place_on(basket)
            break
