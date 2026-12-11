def program(robot):
    greens = ("green", "forest", "olive", "lime", "emerald", "moss", "jade")

    def find(desc, cat):
        return next((o for o in robot.objects() if o.category == cat and o.description == desc), None)

    def in_bowl(b, bowl):
        return (abs(b.pos[0] - bowl.pos[0]) < bowl.size[0] / 2
                and abs(b.pos[1] - bowl.pos[1]) < bowl.size[1] / 2
                and b.pos[2] < bowl.pos[2] + bowl.size[2] + b.size[2])

    objs = robot.objects()
    bowl = next(o for o in objs if o.category == "bowl" and "pink" in o.description.lower())
    blocks = [o for o in objs if o.category == "block"
              and any(g in o.description.lower() for g in greens)]
    for b in blocks:
        for _ in range(5):
            cur = find(b.description, "block") or b
            bw = find(bowl.description, "bowl") or bowl
            if in_bowl(cur, bw):
                break
            try:
                robot.grasp(cur)
                robot.place_on(bw)
            except Exception:
                pass
