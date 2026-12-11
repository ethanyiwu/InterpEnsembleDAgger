def program(robot):
    bowls = [o for o in robot.objects() if o.category == "bowl" and "black" in o.description]
    def d(a, b):
        return math.hypot(a.pos[0] - b.pos[0], a.pos[1] - b.pos[1])
    def pick_back(cands):
        xs = [o.pos[0] for o in cands]
        if max(xs) - min(xs) > 0.05:
            return min(cands, key=lambda o: o.pos[0])
        return min(cands, key=lambda o: o.pos[1])
    if len(bowls) >= 3:
        pairs = [(a, b) for i, a in enumerate(bowls) for b in bowls[i + 1:]]
        e1, e2 = max(pairs, key=lambda p: d(*p))
        others = [o for o in bowls if o is not e1 and o is not e2]
        mid_pt = ((e1.pos[0] + e2.pos[0]) / 2, (e1.pos[1] + e2.pos[1]) / 2)
        middle = min(others, key=lambda o: math.hypot(o.pos[0] - mid_pt[0], o.pos[1] - mid_pt[1]))
        back = pick_back([e1, e2])
    else:
        back = pick_back(bowls)
        middle = [o for o in bowls if o is not back][0]
    robot.grasp(middle)
    robot.place_on(back)
