def program(robot):
    objs = robot.objects()
    ps = sorted([o for o in objs if o.category == "plate"], key=lambda o: o.pos[1])
    left_id, right_id = 0, -1  # in this scene convention, left plate = min y, right plate = max y

    def find(desc):
        return next(o for o in robot.objects() if o.description == desc)

    def plate(idx):
        cur = sorted([o for o in robot.objects() if o.category == "plate"], key=lambda o: o.pos[1])
        return cur[idx]

    def on_plate(obj, p):
        return (abs(obj.pos[0] - p.pos[0]) < p.size[0] / 2 + 0.02
                and abs(obj.pos[1] - p.pos[1]) < p.size[1] / 2 + 0.02
                and obj.pos[2] > p.pos[2])

    def move(desc, idx):
        for t in (None, (0, 0), (0, 0.03)):
            obj, p = find(desc), plate(idx)
            if on_plate(obj, p):
                return
            s = 1 if p.pos[1] >= 0 else -1
            try:
                robot.grasp(obj)
                if t is None:
                    robot.place_on(p)
                else:
                    robot.place_at(p.pos[0] + t[0], p.pos[1] - s * t[1])
            except PrimitiveError:
                continue

    move("white mug", left_id)
    move("yellow and white mug", right_id)
