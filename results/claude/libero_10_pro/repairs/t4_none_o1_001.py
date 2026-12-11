def program(robot):
    objs = robot.objects()
    plates = sorted([o for o in objs if o.category == "plate"], key=lambda o: o.pos[1])
    right_plate, left_plate = plates[0], plates[-1]

    def find(desc):
        return next(o for o in robot.objects() if o.description == desc)

    def seg_dist(p, a, b):
        ax, ay = a[0], a[1]
        dx, dy = b[0] - ax, b[1] - ay
        L = dx * dx + dy * dy
        t = 0.0 if L == 0 else max(0.0, min(1.0, ((p[0] - ax) * dx + (p[1] - ay) * dy) / L))
        return math.hypot(p[0] - (ax + t * dx), p[1] - (ay + t * dy))

    def move(desc, target):
        for _ in range(3):
            try:
                robot.grasp(find(desc))
                break
            except PrimitiveError:
                continue
        else:
            raise PrimitiveError("grasp failed: " + desc)
        robot.place_on(target)

    tasks = [("white mug", left_plate), ("yellow and white mug", right_plate)]
    m0, m1 = find(tasks[0][0]), find(tasks[1][0])
    # Do first the move whose carry path stays clear of the other mug.
    if seg_dist(m1.pos, m0.pos, tasks[0][1].pos) < seg_dist(m0.pos, m1.pos, tasks[1][1].pos):
        tasks.reverse()
    for desc, target in tasks:
        move(desc, target)
