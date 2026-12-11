def program(robot):
    objs = robot.objects()
    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description.lower()]
    tray = next(o for o in objs if o.category == "tray")
    cx = sum(b.pos[0] for b in bowls) / len(bowls)
    cy = sum(b.pos[1] for b in bowls) / len(bowls)
    dx, dy = tray.pos[0] - cx, tray.pos[1] - cy
    n = math.hypot(dx, dy) or 1.0
    dx, dy = dx / n, dy / n
    target = min(bowls, key=lambda b: (b.pos[0] - cx) * dx + (b.pos[1] - cy) * dy)
    robot.grasp(target)
    robot.place_on(tray)
