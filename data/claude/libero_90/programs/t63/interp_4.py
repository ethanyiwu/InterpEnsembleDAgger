def program(robot):
    objs = robot.objects()
    bowls = [o for o in objs if o.category == "bowl"]
    cy = sum(o.pos[1] for o in objs) / len(objs)
    lefts = [b for b in bowls if b.pos[1] > cy] or bowls
    left = max(lefts, key=lambda b: b.pos[1])
    rights = [b for b in bowls if b.pos[1] < cy and b is not left] or [b for b in bowls if b is not left]
    right = min(rights, key=lambda b: b.pos[1])
    tray = next(o for o in objs if o.category == "tray")

    def pick(o):
        for _ in range(3):
            try:
                robot.grasp(o)
                return
            except PrimitiveError:
                pass
        robot.grasp(o)

    pick(left)
    robot.place_on(right)
    pick(right)
    robot.place_on(tray)
