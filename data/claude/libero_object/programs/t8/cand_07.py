def program(robot):
    objs = robot.objects()
    basket = max((o for o in objs if "basket" in (o.category + " " + o.description).lower()),
                 key=lambda o: o.size[0] * o.size[1] * o.size[2])
    tomato_words = {"tomato", "tomatoes", "ketchup", "marinara", "salsa", "passata"}
    targets = [o for o in objs
               if o is not basket and tomato_words & set(o.description.lower().replace("-", " ").split())]
    targets.sort(key=lambda o: math.dist(o.pos[:2], robot.gripper_pos()[:2]))
    for o in targets:
        for _ in range(3):
            try:
                robot.grasp(o)
                robot.place_on(basket)
                break
            except PrimitiveError:
                pass
