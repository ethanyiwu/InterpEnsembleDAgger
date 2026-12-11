def program(robot):
    objects = robot.objects()
    surfaces = objects + robot.fixtures()
    box = next(o for o in objects if o.category == "cookie_box")
    plate = next(o for o in objects if o.category == "plate")

    def bottom(o):
        return o.pos[2] - o.size[2] / 2

    def support(o):
        candidates = [
            s for s in surfaces if s is not o
            and abs(bottom(o) - s.pos[2] - s.size[2] / 2) < 0.01
            and all(abs(o.pos[i] - s.pos[i]) < s.size[i] / 2
                    for i in (0, 1))
        ]
        return min(candidates, key=lambda s: abs(
            bottom(o) - s.pos[2] - s.size[2] / 2), default=None)

    box_support = support(box)
    candidates = []
    for o in objects:
        if o.category != "bowl" or "black" not in o.description.lower().split():
            continue
        if support(o) is not box_support:
            continue
        if box_support is None and abs(bottom(o) - bottom(box)) >= 0.01:
            continue
        gaps = [abs(o.pos[i] - box.pos[i])
                - (o.size[i] + box.size[i]) / 2 for i in (0, 1)]
        if max(gaps) >= 0:
            candidates.append((sum(max(0, g) ** 2 for g in gaps), o))

    bowl = min(candidates, key=lambda item: item[0])[1]
    robot.grasp(bowl)
    robot.place_on(plate)
