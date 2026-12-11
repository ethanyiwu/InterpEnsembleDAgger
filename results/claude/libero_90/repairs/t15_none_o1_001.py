def program(robot):
    bowls = [o for o in robot.objects() if o.category == "bowl" and "black" in o.description.lower()]
    if not bowls:
        bowls = [o for o in robot.objects() if o.category == "bowl"]
    # "Middle" is defined left-to-right from the robot's view, i.e. by y.
    ordered = sorted(bowls, key=lambda o: o.pos[1])
    target = ordered[len(ordered) // 2] if len(ordered) > 2 else ordered[0]
    cabinet = next(f for f in robot.fixtures() if "cabinet" in (f.category + f.description).lower())
    robot.grasp(target)
    robot.place_on(cabinet)
