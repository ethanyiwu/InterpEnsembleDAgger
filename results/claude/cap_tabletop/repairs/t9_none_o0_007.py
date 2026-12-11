def program(robot):
    greens = ("green", "forest", "olive", "lime", "emerald", "moss", "jade")
    objs = robot.objects()
    bowl = next(o for o in objs if o.category == "bowl" and "pink" in o.description.lower())
    blocks = [o for o in objs if o.category == "block"
              and any(g in o.description.lower() for g in greens)]

    def in_bowl(desc):
        cur = next((o for o in robot.objects() if o.description == desc), None)
        if cur is None:
            return False
        return (abs(cur.pos[0] - bowl.pos[0]) < bowl.size[0] / 2
                and abs(cur.pos[1] - bowl.pos[1]) < bowl.size[1] / 2)

    for b in blocks:
        for i in range(6):
            try:
                cur = next((o for o in robot.objects() if o.description == b.description), b)
                robot.grasp(cur)
                if i % 2 == 0:
                    robot.place_on(bowl)
                else:
                    robot.place_at(bowl.pos[0], bowl.pos[1])
            except Exception:
                continue
            if in_bowl(b.description):
                break
