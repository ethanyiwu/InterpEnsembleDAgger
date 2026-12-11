def program(robot):
    cool = {"blue", "green", "cyan", "purple", "violet", "teal", "turquoise", "navy", "indigo", "aqua"}
    objs = robot.objects()
    bowls = [o for o in objs if o.category == "bowl"]
    target = [b for b in bowls if "brown" in b.description.lower().split()][0]
    blocks = [o for o in objs
              if o.category == "block" and cool & set(o.description.lower().split())]
    blocks.sort(key=lambda o: math.hypot(o.pos[0] - target.pos[0], o.pos[1] - target.pos[1]))
    for b in blocks:
        attempts = 0
        while attempts < 3:
            attempts += 1
            try:
                robot.grasp(b)
                robot.place_on(target)
                break
            except PrimitiveError:
                pass
