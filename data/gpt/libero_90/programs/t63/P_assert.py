def program(robot):
    objects = robot.objects()
    bowls = [o for o in objects if o.category == "bowl"]
    trays = [o for o in objects if o.category == "tray"]
    assert len(bowls) == 2 and len(trays) == 1
    left, right = sorted(bowls, key=lambda o: o.pos[1], reverse=True)
    tray = trays[0]
    assert left.pos[1] > right.pos[1]
    assert all(0 < b.size[i] <= tray.size[i] for b in bowls for i in (0, 1))
    robot.grasp(right)
    robot.place_on(tray)
    robot.grasp(left)
    robot.place_on(right)
