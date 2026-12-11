def program(robot):
    bowls = [o for o in robot.objects() if o.category == "bowl" and "black" in o.description.lower()]
    if not bowls:
        bowls = [o for o in robot.objects() if o.category == "bowl"]
    if len(bowls) <= 2:
        target = bowls[0]
    else:
        # "Middle" refers to the order along the forward (x) axis, i.e. the row as seen from the robot.
        ordered = sorted(bowls, key=lambda o: o.pos[0])
        target = ordered[len(ordered) // 2]
    cabinet = next(f for f in robot.fixtures() if "cabinet" in (f.category + f.description).lower())
    robot.grasp(target)
    robot.place_on(cabinet)
