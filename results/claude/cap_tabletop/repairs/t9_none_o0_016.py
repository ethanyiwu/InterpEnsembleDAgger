def program(robot):
    greens = ("green", "forest", "olive", "lime", "emerald", "moss", "jade")

    def state():
        objs = robot.objects()
        bowl = next(o for o in objs if o.category == "bowl" and "pink" in o.description.lower())
        def inside(o):
            return (abs(o.pos[0] - bowl.pos[0]) < bowl.size[0] / 2 and
                    abs(o.pos[1] - bowl.pos[1]) < bowl.size[1] / 2)
        todo = [o for o in objs if o.category == "block"
                and any(g in o.description.lower() for g in greens) and not inside(o)]
        return bowl, todo

    for i in range(12):
        bowl, todo = state()
        if not todo:
            break
        b = todo[0]
        try:
            robot.grasp(b)
            if i % 2 == 0:
                robot.place_on(bowl)
            else:
                robot.place_at(bowl.pos[0], bowl.pos[1])
        except Exception:
            pass
