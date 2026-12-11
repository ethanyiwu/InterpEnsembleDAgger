def program(robot):
    greens = ("green", "forest", "olive", "lime", "emerald", "moss", "jade")

    def find(desc, cat, near):
        cands = [o for o in robot.objects() if o.category == cat and o.description == desc]
        return min(cands, key=lambda o: math.dist(o.pos[:2], near[:2])) if cands else None

    def in_bowl(b, bowl):
        return (abs(b.pos[0] - bowl.pos[0]) < bowl.size[0] / 2
                and abs(b.pos[1] - bowl.pos[1]) < bowl.size[1] / 2)

    objs = robot.objects()
    bowl = next(o for o in objs if o.category == "bowl" and "pink" in o.description.lower())
    blocks = [o for o in objs if o.category == "block"
              and any(g in o.description.lower() for g in greens)]
    for b in blocks:
        desc, last = b.description, b.pos
        for attempt in range(4):
            cur = find(desc, "block", last)
            if cur is None:
                break
            if in_bowl(cur, bowl):
                break
            last = cur.pos
            try:
                robot.grasp(cur)
                if attempt % 2 == 0:
                    robot.place_on(bowl)
                else:
                    robot.place_at(bowl.pos[0], bowl.pos[1])
            except Exception:
                pass
            bowl = find(bowl.description, "bowl", bowl.pos) or bowl
