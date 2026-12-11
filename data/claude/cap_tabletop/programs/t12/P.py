def program(robot):
    objs = robot.objects()
    def find(desc, cat):
        for o in objs:
            if o.description == desc:
                return o
        for o in objs:
            if o.category == cat and desc.split()[0] in o.description:
                return o
    block = find("red block", "block")
    bowl = find("green bowl", "bowl")
    for _ in range(3):
        try:
            robot.grasp(block)
            break
        except PrimitiveError:
            pass
    robot.place_on(bowl)
