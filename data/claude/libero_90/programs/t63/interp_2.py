def program(robot):
    objs = robot.objects()
    bowls = sorted([o for o in objs if o.category == "bowl"], key=lambda o: o.pos[1])
    tray = next(o for o in objs if o.category == "tray")
    right_bowl, left_bowl = bowls[0], bowls[-1]
    robot.grasp(right_bowl)
    robot.place_on(tray)
    robot.grasp(left_bowl)
    robot.place_on(right_bowl)
