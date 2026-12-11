def program(robot):
    objs = robot.objects()
    block = next(o for o in objs if o.category == "block" and "red" in o.description)
    bowl = next(o for o in objs if o.category == "bowl" and "green" in o.description)
    bx, by, _ = bowl.pos
    hx, hy = bowl.size[0] / 2, bowl.size[1] / 2
    inside = [o for o in objs if o is not block and o is not bowl
              and abs(o.pos[0] - bx) <= hx and abs(o.pos[1] - by) <= hy]
    robot.grasp(block)
    if not inside:
        robot.place_at(bx, by)
        return
    r = max(0.0, min(hx, hy) - max(block.size[0], block.size[1]) / 2 - 0.005)
    cands = [(bx, by)] + [(bx + r * math.cos(a * math.pi / 4), by + r * math.sin(a * math.pi / 4))
                          for a in range(8)]
    best = max(cands, key=lambda c: min(math.hypot(c[0] - o.pos[0], c[1] - o.pos[1]) for o in inside))
    robot.place_at(best[0], best[1])
