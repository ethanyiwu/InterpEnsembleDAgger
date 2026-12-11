def program(robot):
    greens = ("green", "forest", "olive", "lime", "emerald", "moss", "jade")

    def scene():
        objs = robot.objects()
        bowl = next(o for o in objs if o.category == "bowl" and "pink" in o.description.lower())
        blocks = [o for o in objs if o.category == "block"
                  and any(g in o.description.lower() for g in greens)]
        return bowl, blocks

    def inside(b, bowl):
        return (abs(b.pos[0] - bowl.pos[0]) < bowl.size[0] / 2
                and abs(b.pos[1] - bowl.pos[1]) < bowl.size[1] / 2)

    for _ in range(10):
        bowl, blocks = scene()
        todo = [b for b in blocks if not inside(b, bowl)]
        if not todo:
            break
        b = todo[0]
        try:
            robot.grasp(b)
            robot.place_on(bowl)
        except Exception:
            pass
