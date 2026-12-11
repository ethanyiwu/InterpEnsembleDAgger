def program(robot):
    bowls = [o for o in robot.objects() if o.category == "bowl" and "black" in o.description.lower()]
    if not bowls:
        bowls = [o for o in robot.objects() if o.category == "bowl"]
    if len(bowls) <= 2:
        target = bowls[0]
    else:
        def total_dist(b):
            return sum(math.hypot(b.pos[0] - o.pos[0], b.pos[1] - o.pos[1]) for o in bowls)
        target = min(bowls, key=total_dist)
    cabinet = next(f for f in robot.fixtures() if "cabinet" in (f.category + f.description).lower())
    robot.grasp(target)
    robot.place_on(cabinet)
