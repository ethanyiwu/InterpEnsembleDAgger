def program(robot):
    objs = robot.objects()
    bowls = sorted([o for o in objs if o.category == "bowl"], key=lambda o: o.pos[1])
    right, left = bowls[0], bowls[-1]
    tray = next(o for o in objs if o.category == "tray")

    def pick_place(obj, target):
        for _ in range(3):
            try:
                robot.grasp(obj)
                robot.place_on(target)
                return
            except PrimitiveError:
                pass
        robot.grasp(obj)
        robot.place_on(target)

    pick_place(right, left)
    pick_place(left, tray)
