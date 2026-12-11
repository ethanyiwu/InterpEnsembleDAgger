def program(robot):
    greens = ("green", "forest", "olive", "lime", "emerald", "moss", "jade")

    def scene():
        objs = robot.objects()
        bowl = next(o for o in objs if o.category == "bowl" and "pink" in o.description.lower())
        blocks = [o for o in objs if o.category == "block"
                  and any(g in o.description.lower() for g in greens)]
        return bowl, blocks

    def inside(o, bowl):
        return (abs(o.pos[0] - bowl.pos[0]) < 0.4 * bowl.size[0]
                and abs(o.pos[1] - bowl.pos[1]) < 0.4 * bowl.size[1])

    bowl, blocks = scene()
    for i in range(3 * len(blocks) + 3):
        bowl, blocks = scene()
        todo = [b for b in blocks if not inside(b, bowl)]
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
