def program(robot):
    greens = ("green", "forest", "olive", "lime", "emerald", "moss", "jade")

    def is_target(o):
        return o.category == "block" and any(g in o.description.lower() for g in greens)

    def get_bowl(objs):
        return next(o for o in objs if o.category == "bowl" and "pink" in o.description.lower())

    def in_bowl(o, bowl):
        return (abs(o.pos[0] - bowl.pos[0]) < bowl.size[0] / 2
                and abs(o.pos[1] - bowl.pos[1]) < bowl.size[1] / 2)

    n = len([o for o in robot.objects() if is_target(o)])
    for attempt in range(4 * n + 2):
        objs = robot.objects()
        bowl = get_bowl(objs)
        todo = [o for o in objs if is_target(o) and not in_bowl(o, bowl)]
        if not todo:
            break
        b = todo[0]
        try:
            robot.grasp(b)
            if attempt % 2 == 0:
                robot.place_on(bowl)
            else:
                robot.place_at(bowl.pos[0], bowl.pos[1])
        except Exception:
            pass
