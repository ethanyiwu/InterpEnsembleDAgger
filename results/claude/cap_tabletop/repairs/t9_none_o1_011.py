def program(robot):
    greens = ("green", "forest", "olive", "lime", "emerald", "moss", "jade")

    def find_bowl():
        return next(o for o in robot.objects() if o.category == "bowl" and "pink" in o.description.lower())

    def in_bowl(o, bowl):
        return (abs(o.pos[0] - bowl.pos[0]) < bowl.size[0] / 2 and
                abs(o.pos[1] - bowl.pos[1]) < bowl.size[1] / 2)

    def count_in(desc):
        bowl = find_bowl()
        return sum(1 for o in robot.objects() if o.description == desc and in_bowl(o, bowl))

    bowl = find_bowl()
    blocks = [o for o in robot.objects() if o.category == "block"
              and any(g in o.description.lower() for g in greens)
              and not in_bowl(o, bowl)]
    for b in blocks:
        start = count_in(b.description)
        for _ in range(5):
            try:
                robot.grasp(b)
                robot.place_on(find_bowl())
            except Exception:
                pass
            if count_in(b.description) > start:
                break
            cands = [o for o in robot.objects() if o.description == b.description
                     and not in_bowl(o, find_bowl())]
            if not cands:
                break
            b = min(cands, key=lambda o: math.dist(o.pos[:2], b.pos[:2]))
