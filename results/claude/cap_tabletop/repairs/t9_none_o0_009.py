def program(robot):
    greens = ("green", "forest", "olive", "lime", "emerald", "moss", "jade")

    def pink_bowl():
        return next(o for o in robot.objects()
                    if o.category == "bowl" and "pink" in o.description.lower())

    def locate(desc, pos):
        cands = [o for o in robot.objects() if o.description == desc]
        return min(cands, key=lambda o: math.dist(o.pos[:2], pos[:2])) if cands else None

    def inside(b, bowl):
        return (abs(b.pos[0] - bowl.pos[0]) < bowl.size[0] / 2 and
                abs(b.pos[1] - bowl.pos[1]) < bowl.size[1] / 2)

    targets = [(o.description, o.pos) for o in robot.objects() if o.category == "block"
               and any(g in o.description.lower() for g in greens)]
    for desc, pos in targets:
        for _ in range(4):
            b, bowl = locate(desc, pos), pink_bowl()
            if b is None or inside(b, bowl):
                break
            pos = b.pos
            try:
                robot.grasp(b)
                robot.place_on(bowl)
            except Exception:
                pass
