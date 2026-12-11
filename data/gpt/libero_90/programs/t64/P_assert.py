def program(robot):
    objects = robot.objects()
    bowls = [o for o in objects if o.category == "bowl"]
    trays = [o for o in objects if o.category == "tray"]
    assert len(bowls) == 2 and len(trays) == 1

    right, left = sorted(bowls, key=lambda o: o.pos[1])
    assert right.pos[1] < left.pos[1]
    tray = trays[0]
    assert all(tray.size[i] >= max(b.size[i] for b in bowls)
               for i in (0, 1))

    robot.grasp(left)
    robot.place_on(tray)
    robot.grasp(right)
    robot.place_on(left)
