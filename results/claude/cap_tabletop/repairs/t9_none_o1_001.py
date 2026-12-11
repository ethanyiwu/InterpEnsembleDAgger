def program(robot):
    forest = ("green", "forest", "olive", "lime", "emerald", "moss", "jade", "brown")

    def is_target(o):
        return o.category == "block" and any(g in o.description.lower() for g in forest)

    def in_bowl(o, bowl):
        return (abs(o.pos[0] - bowl.pos[0]) < bowl.size[0] / 2
                and abs(o.pos[1] - bowl.pos[1]) < bowl.size[1] / 2)

    for _ in range(10):
        objs = robot.objects()
        bowl = next(o for o in objs if o.category == "bowl" and "pink" in o.description.lower())
        todo = [o for o in objs if is_target(o) and not in_bowl(o, bowl)]
        if not todo:
            break
        for b in todo:
            try:
                robot.grasp(b)
                robot.place_on(bowl)
            except Exception:
                pass
