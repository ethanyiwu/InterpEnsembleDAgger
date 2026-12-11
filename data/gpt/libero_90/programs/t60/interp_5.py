def program(robot):
    objects = robot.objects()
    bowl = max((o for o in objects if o.category == "bowl"
                and "black" in o.description.lower()), key=lambda o: o.pos[1])
    tray = next(o for o in objects if o.category == "tray")
    hx = (tray.size[0] - bowl.size[0]) / 2
    hy = (tray.size[1] - bowl.size[1]) / 2
    x = max(tray.pos[0] - hx, min(bowl.pos[0], tray.pos[0] + hx))
    y = max(tray.pos[1] - hy, min(bowl.pos[1], tray.pos[1] + hy))
    robot.grasp(bowl)
    robot.place_at(x, y)
