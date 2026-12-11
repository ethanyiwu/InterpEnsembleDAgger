def program(robot):
    ocean = ("blue", "cyan", "teal", "turquoise", "aqua", "navy", "azure", "cerulean", "sea")
    objs = robot.objects()
    bowl = next((o for o in objs if o.category == "bowl" and "yellow" in o.description.lower()), None)
    if bowl is None:
        return
    bx, by = bowl.pos[0], bowl.pos[1]
    blocks = [o for o in objs if o.category == "block"
              and any(c in o.description.lower() for c in ocean)]
    offsets = [(0.025, 0.025), (-0.025, -0.025), (-0.025, 0.025), (0.025, -0.025)]

    def in_bowl(o):
        return abs(o.pos[0] - bx) < bowl.size[0] / 2 and abs(o.pos[1] - by) < bowl.size[1] / 2

    def current(b):
        cands = [o for o in robot.objects() if o.description == b.description]
        if not cands:
            return b
        return min(cands, key=lambda o: math.hypot(o.pos[0] - b.pos[0], o.pos[1] - b.pos[1])
                   if not in_bowl(o) else 1e9)

    placed = 0
    for b in blocks:
        for attempt in range(3):
            cur = current(b)
            if in_bowl(cur) and attempt > 0:
                break
            try:
                robot.grasp(cur)
            except PrimitiveError:
                continue
            if placed == 0 and attempt == 0:
                robot.place_on(bowl)
            else:
                dx, dy = offsets[(placed + attempt) % len(offsets)]
                robot.place_at(bx + dx, by + dy)
            cands = [o for o in robot.objects() if o.description == b.description]
            if any(in_bowl(o) for o in cands):
                placed += 1
                break
