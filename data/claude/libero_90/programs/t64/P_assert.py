def program(robot):
    objs = robot.objects()
    bowls = [o for o in objs if o.category == "bowl"]
    trays = [o for o in objs if o.category == "tray"]
    assert len(bowls) == 2, f"expected exactly 2 bowls, found {len(bowls)}"
    assert len(trays) == 1, f"expected exactly 1 tray, found {len(trays)}"
    tray = trays[0]

    # Left = larger y, right = smaller y (y points left)
    left, right = sorted(bowls, key=lambda o: o.pos[1], reverse=True)
    assert left.pos[1] - right.pos[1] > 0.05, "bowls are not clearly separated left/right"
    # Lateral separation should dominate so "left/right" is unambiguous
    assert abs(left.pos[1] - right.pos[1]) > abs(left.pos[0] - right.pos[0]), \
        "bowls are arranged front/back rather than left/right"

    # Neither bowl should already be inside the tray or stacked
    for b in bowls:
        inside_tray = (abs(b.pos[0] - tray.pos[0]) < tray.size[0] / 2 and
                       abs(b.pos[1] - tray.pos[1]) < tray.size[1] / 2)
        assert not inside_tray, f"{b.description} is already in the tray"
    assert abs(left.pos[2] - right.pos[2]) < 0.02, "bowls appear to be already stacked"

    # Stack right bowl on left bowl
    robot.grasp(right)
    robot.place_on(left)

    # Move the stack (grasp the bottom bowl) into the tray
    robot.grasp(left)
    robot.place_on(tray)
