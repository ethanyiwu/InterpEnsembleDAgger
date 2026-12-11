def program(robot):
    greens = ("green", "forest", "olive", "lime", "emerald", "moss", "jade")
    objs = robot.objects()
    bowl = next(o for o in objs if o.category == "bowl" and "pink" in o.description.lower())
    bx, by = bowl.pos[0], bowl.pos[1]

    def in_bowl(o):
        return (abs(o.pos[0] - bx) < bowl.size[0] / 2 and
                abs(o.pos[1] - by) < bowl.size[1] / 2)

    def refresh(desc, last):
        cands = [o for o in robot.objects() if o.category == "block" and o.description == desc]
        return min(cands, key=lambda o: math.dist(o.pos[:2], last[:2]))

    blocks = [o for o in objs if o.category == "block"
              and any(g in o.description.lower() for g in greens)]
    for b in blocks:
        desc, last = b.description, b.pos
        for i in range(5):
            cur = refresh(desc, last)
            last = cur.pos
            if in_bowl(cur):
                break
            try:
                robot.grasp(cur)
                if i < 2:
                    robot.place_on(bowl)
                else:
                    robot.place_at(bx, by)
            except Exception:
                pass
