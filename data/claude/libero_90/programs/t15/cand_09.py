def program(robot):
    objs = robot.objects()
    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description.lower()]
    if not bowls:
        bowls = [o for o in objs if o.category == "bowl"]
    # The middle bowl is the one with the smallest total distance to all other bowls.
    target = min(bowls, key=lambda o: sum(math.dist(o.pos[:2], p.pos[:2]) for p in bowls))
    cabinet = next(f for f in robot.fixtures()
                   if "cabinet" in f.category.lower() or "cabinet" in f.description.lower())
    robot.grasp(target)
    robot.place_on(cabinet)
