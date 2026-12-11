def program(robot):
    bowls = [o for o in robot.objects() if o.category == "bowl" and "black" in o.description.lower()]
    if not bowls:
        bowls = [o for o in robot.objects() if o.category == "bowl"]
    if len(bowls) <= 2:
        target = bowls[0]
    else:
        # Find the farthest-apart pair; the middle bowl lies between them.
        best, a, b = -1, bowls[0], bowls[1]
        for i in range(len(bowls)):
            for j in range(i + 1, len(bowls)):
                d = math.dist(bowls[i].pos[:2], bowls[j].pos[:2])
                if d > best:
                    best, a, b = d, bowls[i], bowls[j]
        ax, ay = b.pos[0] - a.pos[0], b.pos[1] - a.pos[1]
        proj = lambda o: (o.pos[0] - a.pos[0]) * ax + (o.pos[1] - a.pos[1]) * ay
        ordered = sorted(bowls, key=proj)
        target = ordered[len(ordered) // 2]
    cabinet = next(f for f in robot.fixtures() if "cabinet" in (f.category + f.description).lower())
    robot.grasp(target)
    robot.place_on(cabinet)
