def program(robot):
    greens = ("green", "forest", "olive", "lime", "emerald", "moss", "jade")

    def get_bowl():
        return next(o for o in robot.objects()
                    if o.category == "bowl" and "pink" in o.description.lower())

    def inside(o, bowl):
        return (abs(o.pos[0] - bowl.pos[0]) < bowl.size[0] / 2 and
                abs(o.pos[1] - bowl.pos[1]) < bowl.size[1] / 2)

    def count_in(desc):
        bowl = get_bowl()
        return sum(1 for o in robot.objects()
                   if o.category == "block" and o.description == desc and inside(o, bowl))

    bowl = get_bowl()
    blocks = [o for o in robot.objects() if o.category == "block"
              and any(g in o.description.lower() for g in greens)
              and not inside(o, bowl)]
    for b in blocks:
        target = b.pos
        for _ in range(5):
            bowl = get_bowl()
            cands = [o for o in robot.objects() if o.category == "block"
                     and o.description == b.description and not inside(o, bowl)]
            if not cands:
                break
            cur = min(cands, key=lambda o: math.dist(o.pos[:2], target[:2]))
            before = count_in(b.description)
            try:
                robot.grasp(cur)
                robot.place_on(bowl)
            except Exception:
                pass
            if count_in(b.description) > before:
                break
            cands = [o for o in robot.objects() if o.category == "block"
                     and o.description == b.description and not inside(o, get_bowl())]
            if cands:
                target = min(cands, key=lambda o: math.dist(o.pos[:2], target[:2])).pos
