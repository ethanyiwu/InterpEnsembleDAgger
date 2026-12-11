def program(robot):
    greens = ("green", "forest", "olive", "lime", "emerald", "moss", "jade")

    def find(desc, near):
        cands = [o for o in robot.objects() if o.description == desc]
        return min(cands, key=lambda o: math.dist(o.pos[:2], near[:2])) if cands else None

    def in_bowl(b, bowl):
        return (abs(b.pos[0] - bowl.pos[0]) < bowl.size[0] / 2
                and abs(b.pos[1] - bowl.pos[1]) < bowl.size[1] / 2)

    objs = robot.objects()
    bowl = next(o for o in objs if o.category == "bowl" and "pink" in o.description.lower())
    blocks = [o for o in objs if o.category == "block"
              and any(g in o.description.lower() for g in greens)]
    for b in blocks:
        for attempt in range(4):
            cur = find(b.description, b.pos) or b
            bw = find(bowl.description, bowl.pos) or bowl
            if in_bowl(cur, bw):
                break
            try:
                robot.grasp(cur)
                if attempt % 2 == 0:
                    robot.place_on(bw)
                else:
                    robot.place_at(bw.pos[0], bw.pos[1])
            except Exception:
                pass
            b = find(b.description, cur.pos) or cur
