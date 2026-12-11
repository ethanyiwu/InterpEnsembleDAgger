def program(robot):
    objs = robot.objects()
    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description.lower()]
    trays = [o for o in objs if o.category == "tray"]

    assert len(bowls) == 2, f"expected exactly 2 black bowls, found {len(bowls)}"
    assert len(trays) == 1, f"expected exactly 1 tray, found {len(trays)}"

    bowls.sort(key=lambda o: o.pos[1])
    right_bowl, left_bowl = bowls[0], bowls[1]
    assert left_bowl.pos[1] - right_bowl.pos[1] > 0.05, "black bowls are not clearly separated left/right"

    tray = trays[0]
    robot.grasp(left_bowl)
    robot.place_on(tray)
