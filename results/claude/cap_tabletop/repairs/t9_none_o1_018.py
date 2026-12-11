def program(robot):
    greens = ("green", "forest", "olive", "lime", "emerald", "moss", "jade")

    def find(desc=None, cat=None):
        for o in robot.objects():
            if (cat is None or o.category == cat) and (desc is None or o.description == desc):
                return o
        return None

    def in_bowl(b, bowl):
        return (abs(b.pos[0] - bowl.pos[0]) < bowl.size[0] / 2
                and abs(b.pos[1] - bowl.pos[1]) < bowl.size[1] / 2
                and b.pos[2] > bowl.pos[2] - 0.01)

    objs = robot.objects()
    bowl = next(o for o in objs if o.category == "bowl" and "pink" in o.description.lower())
    descs = [o.description for o in objs if o.category == "block"
             and any(g in o.description.lower() for g in greens)]
    for d in descs:
        for _ in range(5):
            b = find(d, "block")
            bw = find(bowl.description, "bowl") or bowl
            if b is None or in_bowl(b, bw):
                break
            try:
                robot.grasp(b)
                robot.place_on(bw)
            except Exception:
                pass
