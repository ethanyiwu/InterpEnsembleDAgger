def program(robot):
    objs = robot.objects()
    reds = [o for o in objs if o.category == "block" and "red" in o.description.lower()]
    assert len(reds) == 1, "expected exactly one red block"
    red = reds[0]
    bowls = [o for o in objs if o.category == "bowl"]
    assert len(bowls) >= 1, "expected at least one bowl"

    def dist(o):
        return math.hypot(o.pos[0] - red.pos[0], o.pos[1] - red.pos[1])

    bowls.sort(key=dist)
    if len(bowls) > 1:
        assert dist(bowls[1]) - dist(bowls[0]) > 0.02, "closest bowl is ambiguous"
    target = bowls[0]

    robot.grasp(red)
    robot.place_on(target)
