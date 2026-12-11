def program(robot):
    cool = ("blue", "green", "cyan", "purple", "violet", "teal", "turquoise", "navy", "indigo", "aqua")
    objs = robot.objects()
    bowl = next(o for o in objs if o.category == "bowl" and "brown" in o.description)
    bx, by = bowl.pos[0], bowl.pos[1]
    d = 0.022
    slots = [(bx + d, by + d), (bx - d, by - d), (bx + d, by - d), (bx - d, by + d)]

    def in_bowl(desc):
        for p in robot.objects():
            if p.description == desc:
                return (abs(p.pos[0] - bx) < bowl.size[0] / 2 and
                        abs(p.pos[1] - by) < bowl.size[1] / 2)
        return False

    targets = [o for o in objs
               if o.category == "block" and any(c in o.description.lower() for c in cool)]
    for i, o in enumerate(targets):
        for _ in range(3):
            try:
                cur = next((p for p in robot.objects() if p.description == o.description), o)
                robot.grasp(cur)
                if i < len(slots):
                    robot.place_at(*slots[i])
                else:
                    robot.place_on(bowl)
            except PrimitiveError:
                continue
            if in_bowl(o.description):
                break
