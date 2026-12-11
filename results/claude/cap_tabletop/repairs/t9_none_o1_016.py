def program(robot):
    greens = ("green", "forest", "olive", "lime", "emerald", "moss", "jade")

    def find(desc, cat):
        return [o for o in robot.objects() if o.category == cat and o.description == desc]

    def in_bowl(b, bowl):
        return (abs(b.pos[0] - bowl.pos[0]) < bowl.size[0] / 2
                and abs(b.pos[1] - bowl.pos[1]) < bowl.size[1] / 2)

    objs = robot.objects()
    bowl = next(o for o in objs if o.category == "bowl" and "pink" in o.description.lower())
    blocks = [o for o in objs if o.category == "block"
              and any(g in o.description.lower() for g in greens)]
    for b in blocks:
        for i in range(4):
            cur = min(find(b.description, "block"),
                      key=lambda o: math.dist(o.pos[:2], b.pos[:2]), default=b)
            if i > 0 and in_bowl(cur, bowl):
                break
            try:
                robot.grasp(cur)
                if i % 2 == 0:
                    robot.place_on(bowl)
                else:
                    robot.place_at(bowl.pos[0], bowl.pos[1])
            except Exception:
                pass
            b = cur
            cur = min(find(b.description, "block"),
                      key=lambda o: math.dist(o.pos[:2], bowl.pos[:2]), default=b)
            if in_bowl(cur, bowl):
                break
