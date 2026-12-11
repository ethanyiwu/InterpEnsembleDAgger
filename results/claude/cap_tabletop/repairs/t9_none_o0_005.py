def program(robot):
    greens = ("green", "forest", "olive", "lime", "emerald", "moss", "jade")

    def inside(o, bowl):
        return (abs(o.pos[0] - bowl.pos[0]) < bowl.size[0] / 2
                and abs(o.pos[1] - bowl.pos[1]) < bowl.size[1] / 2)

    for attempt in range(12):
        objs = robot.objects()
        bowl = next(o for o in objs if o.category == "bowl" and "pink" in o.description.lower())
        todo = [o for o in objs if o.category == "block"
                and any(g in o.description.lower() for g in greens)
                and not inside(o, bowl)]
        if not todo:
            break
        g = robot.gripper_pos()
        b = min(todo, key=lambda o: math.dist(o.pos[:2], g[:2]))
        try:
            robot.grasp(b)
            if attempt % 2 == 0:
                robot.place_on(bowl)
            else:
                robot.place_at(bowl.pos[0], bowl.pos[1])
        except Exception:
            pass
