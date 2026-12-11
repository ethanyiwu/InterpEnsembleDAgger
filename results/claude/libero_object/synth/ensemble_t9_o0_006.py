def program(robot):
    def basket():
        return next(o for o in robot.objects() if o.category == "basket")

    def inside(o, b):
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2 and
                abs(o.pos[1] - b.pos[1]) < b.size[1] / 2)

    keys = ("tomato", "ketchup")
    names = {o.description for o in robot.objects()
             if o.category != "basket" and any(k in o.description.lower() for k in keys)}

    for attempt in range(3):
        b = basket()
        pending = [o for o in robot.objects()
                   if o.description in names and not inside(o, b)]
        if not pending:
            break
        g = robot.gripper_pos()
        pending.sort(key=lambda o: math.hypot(o.pos[0] - g[0], o.pos[1] - g[1]))
        for o in pending:
            try:
                robot.grasp(o)
                b = basket()
                if attempt % 2 == 0:
                    robot.place_at(b.pos[0], b.pos[1])
                else:
                    robot.place_on(b)
            except PrimitiveError:
                continue
