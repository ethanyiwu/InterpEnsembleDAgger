def program(robot):
    objs = robot.objects()
    bowls = [o for o in objs if o.category == "bowl" and "pink" in o.description]
    assert len(bowls) == 1, "expected exactly one pink bowl"
    bowl = bowls[0]
    greens = [o for o in objs if o.category == "block" and "green" in o.description]
    assert len(greens) >= 1, "expected at least one forest-colored (green) block"
    for b in greens:
        robot.grasp(b)
        robot.place_on(bowl)
