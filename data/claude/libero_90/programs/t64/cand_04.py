def program(robot):
    bowls = sorted([o for o in robot.objects() if o.category == "bowl"], key=lambda o: o.pos[1])
    right_bowl, left_bowl = bowls[0], bowls[-1]
    tray = next(o for o in robot.objects() if o.category == "tray")
    robot.grasp(left_bowl)
    robot.place_on(tray)
    robot.grasp(right_bowl)
    robot.place_on(left_bowl)
