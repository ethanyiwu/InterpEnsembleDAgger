def program(robot):
    sun_colors = ("yellow", "gold", "golden")
    objs = robot.objects()
    bowl = next(o for o in objs if o.category == "bowl" and "blue" in o.description.lower())
    blocks = [o for o in objs if o.category == "block"
              and any(c in o.description.lower() for c in sun_colors)]
    for b in blocks:
        for _ in range(3):
            try:
                robot.grasp(b)
                robot.place_on(bowl)
            except PrimitiveError:
                continue
            cur = next((o for o in robot.objects() if o.description == b.description), None)
            if cur is None or (abs(cur.pos[0] - bowl.pos[0]) < bowl.size[0] / 2
                               and abs(cur.pos[1] - bowl.pos[1]) < bowl.size[1] / 2):
                break
            b = cur
