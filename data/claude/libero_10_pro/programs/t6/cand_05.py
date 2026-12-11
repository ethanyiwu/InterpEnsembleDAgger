def program(robot):
    objs = robot.objects()

    def find(*words, exclude=None):
        cands = [o for o in objs if o is not exclude and
                 all(w in (o.description + " " + o.category).lower() for w in words)]
        return cands[0]

    plate = min((o for o in objs if "plate" in o.description.lower()),
                key=lambda o: o.size[2])
    mug = find("white", "mug")
    pudding = max((o for o in objs if "chocolate" in o.description.lower()
                   or "pudding" in o.description.lower()),
                  key=lambda o: ("pudding" in o.description.lower()) + ("chocolate" in o.description.lower()))

    def pick(o, tries=3):
        for i in range(tries):
            try:
                robot.grasp(o)
                return
            except PrimitiveError:
                if i == tries - 1:
                    raise

    pick(mug)
    robot.place_on(plate)

    pick(pudding)
    gap = plate.size[1] / 2 + math.hypot(pudding.size[0], pudding.size[1]) / 2 + 0.04
    robot.place_at(plate.pos[0], plate.pos[1] - gap)
