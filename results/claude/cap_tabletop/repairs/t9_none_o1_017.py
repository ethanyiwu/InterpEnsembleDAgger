def program(robot):
    greens = ("green", "forest", "olive", "lime", "emerald", "moss", "jade")

    def find(desc, cat):
        return next((o for o in robot.objects() if o.category == cat and o.description == desc), None)

    def in_bowl(b, bowl):
        cur = find(b.description, "block")
        cb = find(bowl.description, "bowl") or bowl
        if cur is None:
            return False
        return (abs(cur.pos[0] - cb.pos[0]) < cb.size[0] / 2
                and abs(cur.pos[1] - cb.pos[1]) < cb.size[1] / 2)

    objs = robot.objects()
    bowl = next(o for o in objs if o.category == "bowl" and "pink" in o.description.lower())
    blocks = [o for o in objs if o.category == "block"
              and any(g in o.description.lower() for g in greens)]
    for b in blocks:
        for attempt in range(4):
            try:
                cur = find(b.description, "block") or b
                robot.grasp(cur)
                cb = find(bowl.description, "bowl") or bowl
                if attempt % 2 == 0:
                    robot.place_on(cb)
                else:
                    robot.place_at(cb.pos[0], cb.pos[1])
            except Exception:
                continue
            if in_bowl(b, bowl):
                break
