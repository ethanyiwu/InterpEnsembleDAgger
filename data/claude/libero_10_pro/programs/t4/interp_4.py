def program(robot):
    objs = robot.objects()
    plates = sorted([o for o in objs if o.category == "plate"], key=lambda o: o.pos[1])
    right_plate, left_plate = plates[0], plates[-1]
    mugs = [o for o in objs if o.category == "mug"]
    yw = [m for m in mugs if "yellow" in m.description.lower() and "white" in m.description.lower()]
    yw_mug = yw[0] if yw else None
    whites = [m for m in mugs if "white" in m.description.lower() and m is not yw_mug]
    if not whites:
        whites = [m for m in mugs if "white" in m.description.lower()]
    white_mug = None
    if whites:
        g = robot.gripper_pos()
        exact = [m for m in whites if m.description.lower().strip() == "white mug"]
        cands = exact or whites
        white_mug = min(cands, key=lambda m: math.dist(m.pos[:2], g[:2]))
    if white_mug is not None and white_mug is not yw_mug:
        robot.grasp(white_mug)
        robot.place_on(left_plate)
    if yw_mug is not None:
        robot.grasp(yw_mug)
        robot.place_on(right_plate)
    elif white_mug is not None and white_mug is yw_mug:
        robot.grasp(white_mug)
        robot.place_on(left_plate)
