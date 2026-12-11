def program(robot):
    objs = robot.objects()
    mugs = [o for o in objs if o.category == "mug"]
    red = [o for o in mugs if "red" in o.description.lower()]
    mug = red[0] if red else mugs[0]
    plates = [o for o in objs if o.category == "plate"]
    xs = [p.pos[0] for p in plates]
    ys = [p.pos[1] for p in plates]
    if max(xs) - min(xs) > max(ys) - min(ys):
        right_plate = min(plates, key=lambda o: o.pos[0])
    else:
        right_plate = max(plates, key=lambda o: o.pos[1])
    for _ in range(3):
        try:
            robot.grasp(mug)
            break
        except Exception:
            mug = next((o for o in robot.objects() if o.description == mug.description), mug)
    robot.place_on(right_plate)
