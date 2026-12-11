def program(robot):
    greens = ("green", "forest", "olive", "lime", "emerald", "moss", "jade")

    def is_target(o):
        return o.category == "block" and any(g in o.description.lower() for g in greens)

    def get_bowl(objs):
        return next(o for o in objs if o.category == "bowl" and "pink" in o.description.lower())

    def inside(o, bowl):
        return (abs(o.pos[0] - bowl.pos[0]) < bowl.size[0] / 2
                and abs(o.pos[1] - bowl.pos[1]) < bowl.size[1] / 2)

    n = sum(1 for o in robot.objects() if is_target(o))
    for _ in range(4 * max(n, 1)):
        objs = robot.objects()
        bowl = get_bowl(objs)
        todo = [o for o in objs if is_target(o) and not inside(o, bowl)]
        if not todo:
            break
        g = robot.gripper_pos()
        b = min(todo, key=lambda o: math.dist(o.pos[:2], g[:2]))
        try:
            robot.grasp(b)
            robot.place_on(bowl)
        except Exception:
            pass
