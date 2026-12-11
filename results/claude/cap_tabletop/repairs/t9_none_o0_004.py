def program(robot):
    greens = ("green", "forest", "olive", "lime", "emerald", "moss", "jade")

    def scene():
        objs = robot.objects()
        bowl = next(o for o in objs if o.category == "bowl" and "pink" in o.description.lower())
        blocks = [o for o in objs if o.category == "block"
                  and any(g in o.description.lower() for g in greens)]
        return bowl, blocks

    def in_bowl(o, bowl):
        return (abs(o.pos[0] - bowl.pos[0]) < bowl.size[0] / 2
                and abs(o.pos[1] - bowl.pos[1]) < bowl.size[1] / 2)

    bowl, blocks = scene()
    for _ in range(3 * len(blocks) + 3):
        bowl, blocks = scene()
        pending = [b for b in blocks if not in_bowl(b, bowl)]
        if not pending:
            break
        g = robot.gripper_pos()
        b = min(pending, key=lambda o: math.dist(o.pos, g))
        try:
            robot.grasp(b)
            robot.place_on(bowl)
        except Exception:
            pass
