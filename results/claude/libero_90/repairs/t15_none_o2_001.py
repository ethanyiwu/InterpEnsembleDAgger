def program(robot):
    bowls = [o for o in robot.objects() if o.category == "bowl" and "black" in o.description.lower()]
    if not bowls:
        bowls = [o for o in robot.objects() if o.category == "bowl"]
    if len(bowls) <= 2:
        target = bowls[0]
    else:
        # Middle along the axis with the largest spread.
        xs = [o.pos[0] for o in bowls]
        ys = [o.pos[1] for o in bowls]
        axis = 0 if (max(xs) - min(xs)) >= (max(ys) - min(ys)) else 1
        ordered = sorted(bowls, key=lambda o: o.pos[axis])
        target = ordered[len(ordered) // 2]
    cabinet = next(f for f in robot.fixtures() if "cabinet" in (f.category + f.description).lower())
    robot.grasp(target)
    robot.place_on(cabinet)
