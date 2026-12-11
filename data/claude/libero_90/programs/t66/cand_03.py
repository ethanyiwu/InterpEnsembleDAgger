def program(robot):
    objs = robot.objects()
    mugs = [o for o in objs if o.category == "mug"]
    red = [o for o in mugs if "red" in o.description.lower().split()]
    mug = red[0] if red else mugs[0]
    plates = [o for o in objs if o.category == "plate"]
    target = min(plates, key=lambda o: o.pos[1])
    for _ in range(3):
        try:
            robot.grasp(mug)
            break
        except PrimitiveError:
            pass
    robot.place_on(target)
