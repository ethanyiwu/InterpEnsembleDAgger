def program(robot):
    greens = ("green", "forest", "olive", "lime", "emerald", "moss", "jade")

    def refresh(o):
        cands = [c for c in robot.objects() if c.description == o.description and c.category == o.category]
        return min(cands, key=lambda c: math.dist(c.pos, o.pos)) if cands else o

    def in_bowl(o, bowl):
        return (abs(o.pos[0] - bowl.pos[0]) < bowl.size[0] / 2
                and abs(o.pos[1] - bowl.pos[1]) < bowl.size[1] / 2)

    objs = robot.objects()
    bowl = next(o for o in objs if o.category == "bowl" and "pink" in o.description.lower())
    blocks = [o for o in objs if o.category == "block"
              and any(g in o.description.lower() for g in greens)]
    for b in blocks:
        for _ in range(5):
            b = refresh(b)
            bowl = refresh(bowl)
            if in_bowl(b, bowl):
                break
            try:
                robot.grasp(b)
                robot.place_on(bowl)
            except Exception:
                pass
