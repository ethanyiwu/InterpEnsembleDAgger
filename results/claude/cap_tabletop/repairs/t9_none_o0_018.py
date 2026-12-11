def program(robot):
    greens = ("green", "forest", "olive", "lime", "emerald", "moss", "jade")

    def find_bowl(objs):
        return next(o for o in objs if o.category == "bowl" and "pink" in o.description.lower())

    def is_green(o):
        return o.category == "block" and any(g in o.description.lower() for g in greens)

    def in_bowl(o, bowl):
        return (abs(o.pos[0] - bowl.pos[0]) < bowl.size[0] / 2
                and abs(o.pos[1] - bowl.pos[1]) < bowl.size[1] / 2)

    for _ in range(10):
        objs = robot.objects()
        bowl = find_bowl(objs)
        todo = [o for o in objs if is_green(o) and not in_bowl(o, bowl)]
        if not todo:
            break
        b = todo[0]
        try:
            robot.grasp(b)
        except Exception:
            continue
        try:
            robot.place_on(bowl)
        except Exception:
            try:
                robot.place_at(bowl.pos[0], bowl.pos[1])
            except Exception:
                pass
        objs = robot.objects()
        bowl = find_bowl(objs)
        if any(is_green(o) and o.description == b.description and not in_bowl(o, bowl)
               for o in objs):
            try:
                robot.grasp(next(o for o in objs if is_green(o)
                                 and o.description == b.description and not in_bowl(o, bowl)))
                robot.place_at(bowl.pos[0], bowl.pos[1])
            except Exception:
                pass
