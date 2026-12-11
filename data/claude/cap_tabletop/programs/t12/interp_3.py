def program(robot):
    objs = robot.objects()
    def dist(o):
        return math.sqrt(o.pos[0] ** 2 + o.pos[1] ** 2 + o.pos[2] ** 2)
    blocks = [o for o in objs if o.category == "block" and "red" in o.description.lower()]
    bowls = [o for o in objs if o.category == "bowl" and "green" in o.description.lower()]
    block = min(blocks, key=dist)
    bowl = min(bowls, key=dist)
    robot.grasp(block)
    robot.place_on(bowl)
