def program(robot):
    ocean = ("blue", "cyan", "teal", "turquoise", "aqua", "navy", "azure", "cerulean", "sea")
    objs = robot.objects()
    bowl = next((o for o in objs if o.category == "bowl" and "yellow" in o.description.lower()), None)
    if bowl is None:
        return
    blocks = [o for o in objs if o.category == "block"
              and any(c in o.description.lower() for c in ocean)]
    n = len(blocks)
    r = 0.0 if n <= 1 else min(0.03, bowl.size[0] / 2 - 0.035)

    def in_bowl(desc):
        o = next((o for o in robot.objects() if o.description == desc), None)
        return o is not None and abs(o.pos[0] - bowl.pos[0]) < bowl.size[0] / 2 \
            and abs(o.pos[1] - bowl.pos[1]) < bowl.size[1] / 2

    for i, b in enumerate(blocks):
        a = 2 * math.pi * i / max(n, 1)
        tx, ty = bowl.pos[0] + r * math.cos(a), bowl.pos[1] + r * math.sin(a)
        for _ in range(3):
            try:
                cur = next((o for o in robot.objects() if o.description == b.description), b)
                robot.grasp(cur)
                if r == 0.0:
                    robot.place_on(bowl)
                else:
                    robot.place_at(tx, ty)
            except PrimitiveError:
                continue
            if in_bowl(b.description):
                break
