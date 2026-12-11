def program(robot):
    greens = ("green", "forest", "olive", "lime", "emerald", "moss", "jade")

    def find(desc, cat, near):
        c = [o for o in robot.objects() if o.category == cat and o.description == desc]
        return min(c, key=lambda o: math.dist(o.pos[:2], near[:2])) if c else None

    def in_bowl(o, bowl):
        return (abs(o.pos[0] - bowl.pos[0]) < bowl.size[0] / 2
                and abs(o.pos[1] - bowl.pos[1]) < bowl.size[1] / 2
                and o.pos[2] > bowl.pos[2] - 0.01)

    objs = robot.objects()
    bowl = next(o for o in objs if o.category == "bowl" and "pink" in o.description.lower())
    blocks = [o for o in objs if o.category == "block"
              and any(g in o.description.lower() for g in greens)]
    for b in blocks:
        cur = b
        for _ in range(5):
            try:
                robot.grasp(cur)
                robot.place_on(bowl)
            except Exception:
                pass
            bowl = find(bowl.description, "bowl", bowl.pos) or bowl
            cur = find(b.description, "block", cur.pos) or cur
            if in_bowl(cur, bowl):
                break
