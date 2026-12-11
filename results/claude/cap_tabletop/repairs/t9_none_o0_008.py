def program(robot):
    greens = ("green", "forest", "olive", "lime", "emerald", "moss", "jade")

    def is_green(o):
        return o.category == "block" and any(g in o.description.lower() for g in greens)

    def get_bowl(objs):
        return next(o for o in objs if o.category == "bowl" and "pink" in o.description.lower())

    def inside(o, bowl):
        return (abs(o.pos[0] - bowl.pos[0]) < 0.4 * bowl.size[0]
                and abs(o.pos[1] - bowl.pos[1]) < 0.4 * bowl.size[1])

    def count_in(objs):
        bowl = get_bowl(objs)
        return sum(1 for o in objs if is_green(o) and inside(o, bowl))

    objs = robot.objects()
    bowl = get_bowl(objs)
    blocks = [o for o in objs if is_green(o) and not inside(o, bowl)]
    done = count_in(objs)

    for b in blocks:
        target = b
        for attempt in range(6):
            try:
                robot.grasp(target)
                if attempt % 2 == 0:
                    robot.place_on(bowl)
                else:
                    robot.place_at(bowl.pos[0], bowl.pos[1])
            except Exception:
                pass
            objs = robot.objects()
            bowl = get_bowl(objs)
            n = count_in(objs)
            if n > done:
                done = n
                break
            cands = [o for o in objs if o.description == b.description and not inside(o, bowl)]
            if cands:
                target = min(cands, key=lambda o: math.hypot(o.pos[0] - target.pos[0],
                                                             o.pos[1] - target.pos[1]))
