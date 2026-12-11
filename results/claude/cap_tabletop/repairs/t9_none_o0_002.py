def program(robot):
    greens = ("green", "forest", "olive", "lime", "emerald", "moss", "jade")

    def find(desc, near):
        c = [o for o in robot.objects() if o.description == desc]
        return min(c, key=lambda o: math.dist(o.pos[:2], near[:2])) if c else None

    def inside(b, bowl):
        return all(abs(b.pos[i] - bowl.pos[i]) < bowl.size[i] / 2 for i in (0, 1))

    objs = robot.objects()
    bowl = next(o for o in objs if o.category == "bowl" and "pink" in o.description.lower())
    blocks = [o for o in objs if o.category == "block"
              and any(g in o.description.lower() for g in greens)]
    for b in blocks:
        for attempt in range(5):
            try:
                robot.grasp(b)
                if attempt % 2 == 0:
                    robot.place_on(bowl)
                else:
                    robot.place_at(bowl.pos[0], bowl.pos[1])
            except Exception:
                pass
            b = find(b.description, b.pos) or b
            bowl = find(bowl.description, bowl.pos) or bowl
            if inside(b, bowl):
                break
