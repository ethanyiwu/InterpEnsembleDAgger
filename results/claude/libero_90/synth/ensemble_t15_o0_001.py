def program(robot):
    objs = robot.objects()
    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description.lower()]
    if not bowls:
        bowls = [o for o in objs if o.category == "bowl"]
    # "Middle" is taken left-to-right (along y), the median by y.
    ordered = sorted(bowls, key=lambda o: o.pos[1])
    target = ordered[len(ordered) // 2] if len(ordered) >= 3 else ordered[0]
    cabinet = next(f for f in robot.fixtures() if "cabinet" in (f.category + " " + f.description).lower())
    robot.grasp(target)
    robot.place_on(cabinet)
