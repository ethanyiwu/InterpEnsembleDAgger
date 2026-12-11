def program(robot):
    greens = ("green", "forest", "olive", "lime", "emerald", "moss", "jade")

    def in_bowl(o, bowl):
        return (abs(o.pos[0] - bowl.pos[0]) < bowl.size[0] / 2
                and abs(o.pos[1] - bowl.pos[1]) < bowl.size[1] / 2)

    for _ in range(12):
        objs = robot.objects()
        bowl = next(o for o in objs if o.category == "bowl" and "pink" in o.description.lower())
        todo = [o for o in objs if o.category == "block"
                and any(g in o.description.lower() for g in greens)
                and not in_bowl(o, bowl)]
        if not todo:
            break
        b = min(todo, key=lambda o: math.dist(o.pos[:2], robot.gripper_pos()[:2]))
        try:
            robot.grasp(b)
            robot.place_on(bowl)
        except Exception:
            pass
