def program(robot):
    bowls = [o for o in robot.objects() if o.category == "bowl" and "black" in o.description.lower()]
    cx = sum(b.pos[0] for b in bowls) / len(bowls)
    cy = sum(b.pos[1] for b in bowls) / len(bowls)
    target = min(bowls, key=lambda b: math.hypot(b.pos[0] - cx, b.pos[1] - cy))
    cabinet = next(f for f in robot.fixtures() if "cabinet" in (f.category + " " + f.description).lower())
    robot.grasp(target)
    robot.place_on(cabinet)
