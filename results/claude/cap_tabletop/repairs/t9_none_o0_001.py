def program(robot):
    greens = ("green", "forest", "olive", "lime", "emerald", "moss", "jade")
    objs = robot.objects()
    bowl = next(o for o in objs if o.category == "bowl" and "pink" in o.description.lower())
    blocks = [o for o in objs if o.category == "block"
              and any(g in o.description.lower() for g in greens)]

    def in_bowl(desc):
        bx, by = bowl.pos[0], bowl.pos[1]
        hx, hy = bowl.size[0] / 2, bowl.size[1] / 2
        for o in robot.objects():
            if o.category == "block" and o.description == desc:
                if abs(o.pos[0] - bx) <= hx and abs(o.pos[1] - by) <= hy:
                    return True
        return False

    def current(desc, ref):
        cands = [o for o in robot.objects() if o.category == "block" and o.description == desc]
        if not cands:
            return ref
        return min(cands, key=lambda o: math.hypot(o.pos[0] - ref.pos[0], o.pos[1] - ref.pos[1]))

    for b in blocks:
        for attempt in range(4):
            if in_bowl(b.description):
                break
            try:
                robot.grasp(current(b.description, b))
                if attempt % 2 == 0:
                    robot.place_on(bowl)
                else:
                    robot.place_at(bowl.pos[0], bowl.pos[1])
            except Exception:
                pass
