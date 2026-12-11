def program(robot):
    bowls = [o for o in robot.objects() if o.category == "bowl" and "black" in o.description.lower()]
    if not bowls:
        bowls = [o for o in robot.objects() if o.category == "bowl"]
    # "Middle" taken as the median bowl in the left-right (y) direction, as seen from the front.
    ordered = sorted(bowls, key=lambda o: o.pos[1])
    target = ordered[len(ordered) // 2]
    cabinet = next(f for f in robot.fixtures() if "cabinet" in (f.category + f.description).lower())
    robot.grasp(target)
    robot.place_on(cabinet)
