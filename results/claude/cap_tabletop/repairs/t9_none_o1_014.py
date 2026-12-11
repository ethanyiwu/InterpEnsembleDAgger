def program(robot):
    greens = ("green", "forest", "olive", "lime", "emerald", "moss", "jade")

    def find_bowl():
        return next(o for o in robot.objects()
                    if o.category == "bowl" and "pink" in o.description.lower())

    def in_bowl(o, bowl):
        return (abs(o.pos[0] - bowl.pos[0]) < bowl.size[0] / 2
                and abs(o.pos[1] - bowl.pos[1]) < bowl.size[1] / 2)

    def current(desc, last_pos):
        cands = [o for o in robot.objects() if o.category == "block" and o.description == desc]
        return min(cands, key=lambda o: math.dist(o.pos, last_pos)) if cands else None

    blocks = [o for o in robot.objects() if o.category == "block"
              and any(g in o.description.lower() for g in greens)]
    for b in blocks:
        desc, last = b.description, b.pos
        for attempt in range(4):
            bowl = find_bowl()
            cur = current(desc, last)
            if cur is None:
                break
            last = cur.pos
            if in_bowl(cur, bowl):
                break
            try:
                robot.grasp(cur)
                if attempt % 2 == 0:
                    robot.place_on(bowl)
                else:
                    robot.place_at(bowl.pos[0], bowl.pos[1])
            except Exception:
                pass
            cur = current(desc, last)
            if cur is not None:
                last = cur.pos
                if in_bowl(cur, find_bowl()):
                    break
