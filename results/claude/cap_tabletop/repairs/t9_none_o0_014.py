def program(robot):
    forest = ("green", "forest", "olive", "lime", "emerald", "moss", "jade", "brown")
    objs = robot.objects()
    bowl = next(o for o in objs if o.category == "bowl" and "pink" in o.description.lower())
    blocks = [o for o in objs if o.category == "block"
              and any(g in o.description.lower() for g in forest)]

    def in_bowl(desc):
        for o in robot.objects():
            if o.category == "block" and o.description == desc:
                return (abs(o.pos[0] - bowl.pos[0]) < bowl.size[0] / 2 and
                        abs(o.pos[1] - bowl.pos[1]) < bowl.size[1] / 2)
        return False

    for b in blocks:
        for _ in range(3):
            try:
                cur = next((o for o in robot.objects()
                            if o.category == "block" and o.description == b.description), b)
                robot.grasp(cur)
                robot.place_on(bowl)
                if in_bowl(b.description):
                    break
            except Exception:
                pass
