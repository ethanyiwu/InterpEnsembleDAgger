def program(robot):
    objs = robot.objects()
    mugs = [o for o in objs if o.category == "mug"]
    red = [m for m in mugs if m.description.lower() == "red mug"] or \
          [m for m in mugs if "red" in m.description.lower().split()]
    mug = red[0]
    plates = [o for o in objs if o.category == "plate"]
    left_plate = max(plates, key=lambda p: p.pos[1])
    for _ in range(3):
        try:
            robot.grasp(mug)
            break
        except Exception:
            continue
    robot.place_on(left_plate)
