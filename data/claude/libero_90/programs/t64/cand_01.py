def program(robot):
    bowls = sorted([o for o in robot.objects() if o.category == "bowl"], key=lambda o: o.pos[1])
    right, left = bowls[0], bowls[-1]
    tray = next(o for o in robot.objects() if o.category == "tray")

    def pick(obj, tries=3):
        for i in range(tries):
            try:
                robot.grasp(obj)
                return
            except PrimitiveError:
                if i == tries - 1:
                    raise

    # Put the left bowl in the tray, then stack the right bowl on it
    pick(left)
    robot.place_on(tray)
    pick(right)
    robot.place_on(left)
