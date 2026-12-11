def program(robot):
    greens = ("green", "forest", "olive", "lime", "emerald", "moss", "jade")

    def find(desc):
        return next((o for o in robot.objects() if o.description == desc), None)

    def bowl_now():
        return next(o for o in robot.objects()
                    if o.category == "bowl" and "pink" in o.description.lower())

    def in_bowl(b, bowl):
        return (abs(b.pos[0] - bowl.pos[0]) < bowl.size[0] / 2
                and abs(b.pos[1] - bowl.pos[1]) < bowl.size[1] / 2
                and b.pos[2] < bowl.pos[2] + bowl.size[2] + 0.05)

    blocks = [o.description for o in robot.objects() if o.category == "block"
              and any(g in o.description.lower() for g in greens)]
    for desc in blocks:
        for _ in range(5):
            b, bowl = find(desc), bowl_now()
            if b is None or in_bowl(b, bowl):
                break
            try:
                robot.grasp(b)
                robot.place_on(bowl_now())
            except Exception:
                pass
