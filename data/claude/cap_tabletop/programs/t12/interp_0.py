def program(robot):
    def color(o):
        return o.description.lower().replace(o.category.lower(), "").strip()

    objs = robot.objects()
    block = next(o for o in objs if o.category == "block" and color(o) == "red")
    bowl = next(o for o in objs if o.category == "bowl" and color(o) == "green")
    robot.grasp(block)
    robot.place_on(bowl)
