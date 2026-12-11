def program(robot):
    def find(desc):
        return next(o for o in robot.objects() if o.description == desc)

    def plate(idx):
        # "left"/"right" are from the viewer's (camera's) perspective, which faces the robot:
        # left plate = min y, right plate = max y
        cur = sorted([o for o in robot.objects() if o.category == "plate"],
                     key=lambda o: o.pos[1])
        return cur[idx]

    def move(desc, idx):
        for t in (None, (0, 0), (0, 0.03)):
            obj, p = find(desc), plate(idx)
            s = 1 if p.pos[1] >= 0 else -1
            try:
                robot.grasp(obj)
                if t is None:
                    robot.place_on(p)
                else:
                    robot.place_at(p.pos[0] + t[0], p.pos[1] - s * t[1])
                return
            except PrimitiveError:
                continue

    move("white mug", 0)
    move("yellow and white mug", -1)
