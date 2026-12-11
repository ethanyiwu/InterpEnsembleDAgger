def program(robot):
    fridge_kw = ["milk", "juice", "cream cheese", "butter", "yogurt", "cheese",
                 "egg", "pudding", "meat", "chicken", "lettuce", "vegetable"]
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    items = [o for o in objs if o is not basket and
             any(k in (o.description + " " + o.category).lower() for k in fridge_kw)]
    gp = robot.gripper_pos()
    items.sort(key=lambda o: math.hypot(o.pos[0] - gp[0], o.pos[1] - gp[1]))
    for o in items:
        for _ in range(3):
            try:
                robot.grasp(o)
                robot.place_on(basket)
                break
            except PrimitiveError:
                continue
