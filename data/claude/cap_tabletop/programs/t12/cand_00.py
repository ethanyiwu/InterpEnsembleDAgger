def program(robot):
    objs = robot.objects()

    def find(color, category):
        for o in objs:
            if o.category == category and color in o.description.lower():
                return o
        for o in objs:
            if color in o.description.lower() and category in o.description.lower():
                return o
        return None

    block = find("red", "block")
    bowl = find("green", "bowl")

    for _ in range(3):
        try:
            robot.grasp(block)
            break
        except PrimitiveError:
            continue
    robot.place_on(bowl)
