def program(robot):
    ocean = ("blue", "cyan", "teal", "turquoise", "aqua", "navy", "azure", "cerulean", "sea")

    def find(desc):
        return next((o for o in robot.objects() if o.description == desc), None)

    def inside(o, bowl):
        return (abs(o.pos[0] - bowl.pos[0]) < bowl.size[0] / 2 and
                abs(o.pos[1] - bowl.pos[1]) < bowl.size[1] / 2)

    objs = robot.objects()
    bowl = next((o for o in objs if o.category == "bowl" and "yellow" in o.description.lower()), None)
    if bowl is None:
        return
    blocks = [o for o in objs if o.category == "block"
              and any(c in o.description.lower() for c in ocean)]
    r = min(bowl.size[0], bowl.size[1]) / 4
    for i, b in enumerate(blocks):
        a = 2 * math.pi * i / max(len(blocks), 1)
        for attempt in range(4):
            cur = find(b.description) or b
            if inside(cur, bowl):
                break
            try:
                robot.grasp(cur)
            except PrimitiveError:
                continue
            if attempt == 0 and i == 0:
                robot.place_on(bowl)
            else:
                robot.place_at(bowl.pos[0] + r * math.cos(a), bowl.pos[1] + r * math.sin(a))
