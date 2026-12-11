def program(robot):
    bowls = [o for o in robot.objects() if o.category == "bowl" and "black" in o.description.lower()]
    if not bowls:
        bowls = [o for o in robot.objects() if o.category == "bowl"]
    # The middle bowl is the one with the smallest total distance to all the other bowls.
    target = min(bowls, key=lambda o: sum(math.dist(o.pos[:2], p.pos[:2]) for p in bowls))
    cabinet = next((f for f in robot.fixtures() if "cabinet" in f.category.lower() or "cabinet" in f.description.lower()),
                   robot.fixtures()[0])
    robot.grasp(target)
    robot.place_on(cabinet)
