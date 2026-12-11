def program(robot):
    objs = robot.objects()
    bowls = [o for o in objs if o.category == "bowl"]
    trays = [o for o in objs if o.category == "tray"]
    assert len(bowls) == 2, f"expected exactly 2 bowls, found {len(bowls)}"
    assert len(trays) == 1, f"expected exactly 1 tray, found {len(trays)}"
    tray = trays[0]

    # "left" = larger y, "right" = smaller y
    right_bowl, left_bowl = sorted(bowls, key=lambda o: o.pos[1])
    assert left_bowl.pos[1] - right_bowl.pos[1] > 0.05, "bowls not clearly separated left/right"

    # Both bowls should be resting on the table, not already stacked or in the tray
    for b in bowls:
        assert abs(b.pos[2] - right_bowl.pos[2]) < 0.02, "bowls not at the same height (already stacked?)"
        in_tray = (abs(b.pos[0] - tray.pos[0]) < tray.size[0] / 2 and
                   abs(b.pos[1] - tray.pos[1]) < tray.size[1] / 2)
        assert not in_tray, "a bowl is already in the tray"

    # Stack left bowl on right bowl
    robot.grasp(left_bowl)
    robot.place_on(right_bowl)

    # Move the stack (by grasping the bottom bowl) into the tray
    robot.grasp(right_bowl)
    robot.place_on(tray)
