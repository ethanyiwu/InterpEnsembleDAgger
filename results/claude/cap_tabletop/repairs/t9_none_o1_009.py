def program(robot):
    greens = ("green", "forest", "olive", "lime", "emerald", "moss", "jade")
    objs = robot.objects()
    bowl = next(o for o in objs if o.category == "bowl" and "pink" in o.description.lower())
    blocks = [o for o in objs if o.category == "block"
              and any(g in o.description.lower() for g in greens)]

    def in_bowl(desc):
        bw = next(o for o in robot.objects() if o.category == "bowl" and "pink" in o.description.lower())
        for o in robot.objects():
            if o.category == "block" and o.description == desc:
                if (abs(o.pos[0] - bw.pos[0]) < bw.size[0] / 2 and
                        abs(o.pos[1] - bw.pos[1]) < bw.size[1] / 2):
                    return True
        return False

    for b in blocks:
        for i in range(4):
            cur = min((o for o in robot.objects()
                       if o.category == "block" and o.description == b.description),
                      key=lambda o: math.dist(o.pos[:2], b.pos[:2]), default=b)
            try:
                robot.grasp(cur)
                if i % 2 == 0:
                    robot.place_on(bowl)
                else:
                    robot.place_at(bowl.pos[0], bowl.pos[1])
            except Exception:
                continue
            if in_bowl(b.description):
                break
