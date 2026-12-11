def program(robot):
    bowls = [o for o in robot.objects() if o.category == "bowl" and "black" in o.description.lower()]
    if not bowls:
        bowls = [o for o in robot.objects() if o.category == "bowl"]
    if len(bowls) <= 2:
        target = bowls[0]
    else:
        xs = [b.pos[0] for b in bowls]
        ys = [b.pos[1] for b in bowls]
        axis = 1 if (max(ys) - min(ys)) > 3.0 * (max(xs) - min(xs)) else 0
        ordered = sorted(bowls, key=lambda b: b.pos[axis])
        target = ordered[len(ordered) // 2]
    cabinet = next(f for f in robot.fixtures() if "cabinet" in (f.category + f.description).lower())
    robot.grasp(target)
    robot.place_on(cabinet)
