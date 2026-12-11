def program(robot):
    objs = robot.objects()
    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description.lower()]
    if not bowls:
        bowls = [o for o in objs if o.category == "bowl"]
    # "Middle" is taken front-to-back (along x), the median by x.
    ordered = sorted(bowls, key=lambda o: o.pos[0])
    target = ordered[len(ordered) // 2]
    cabinet = next(f for f in robot.fixtures() if "cabinet" in (f.category + " " + f.description).lower())
    robot.grasp(target)
    robot.place_on(cabinet)
