def program(robot):
    greens = ("green", "forest", "olive", "lime", "emerald", "moss", "jade")

    def find_bowl():
        return next(o for o in robot.objects()
                    if o.category == "bowl" and "pink" in o.description.lower())

    def inside(o, bowl):
        return (abs(o.pos[0] - bowl.pos[0]) < bowl.size[0] / 2
                and abs(o.pos[1] - bowl.pos[1]) < bowl.size[1] / 2)

    bowl = find_bowl()
    blocks = [o for o in robot.objects() if o.category == "block"
              and any(g in o.description.lower() for g in greens)]
    for b in blocks:
        cur = b
        for _ in range(4):
            try:
                robot.grasp(cur)
                robot.place_on(bowl)
            except Exception:
                pass
            bowl = find_bowl()
            same = [o for o in robot.objects()
                    if o.category == "block" and o.description == b.description]
            if not same:
                continue
            if any(inside(o, bowl) for o in same) and len(same) == 1:
                break
            out = [o for o in same if not inside(o, bowl)]
            if not out:
                break
            cur = min(out, key=lambda o: math.dist(o.pos[:2], cur.pos[:2]))
