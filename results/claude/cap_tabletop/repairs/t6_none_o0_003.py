def program(robot):
    ocean = ("blue", "cyan", "teal", "turquoise", "aqua", "navy", "azure", "cerulean", "sea")
    objs = robot.objects()
    bowl = next((o for o in objs if o.category == "bowl" and "yellow" in o.description.lower()), None)
    if bowl is None:
        return
    blocks = [o for o in objs if o.category == "block"
              and any(c in o.description.lower() for c in ocean)]
    r = max(0.0, min(bowl.size[0], bowl.size[1]) / 2 - 0.035)

    def in_bowl(desc):
        cur = next((o for o in robot.objects() if o.description == desc), None)
        if cur is None:
            return False
        return math.hypot(cur.pos[0] - bowl.pos[0], cur.pos[1] - bowl.pos[1]) < min(bowl.size[0], bowl.size[1]) / 2

    n = max(1, len(blocks))
    for i, b in enumerate(blocks):
        for attempt in range(4):
            cur = next((o for o in robot.objects() if o.description == b.description), b)
            try:
                robot.grasp(cur)
                if attempt % 2 == 0:
                    robot.place_on(bowl)
                else:
                    a = 2 * math.pi * i / n
                    robot.place_at(bowl.pos[0] + r * math.cos(a), bowl.pos[1] + r * math.sin(a))
            except PrimitiveError:
                continue
            if in_bowl(b.description):
                break
