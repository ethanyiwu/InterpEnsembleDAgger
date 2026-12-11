def program(robot):
    sun = ("yellow", "orange", "red", "gold", "amber", "sunset", "sunrise", "crimson", "scarlet")
    objs = robot.objects()
    bowl = next(o for o in objs if o.category == "bowl" and "blue" in o.description.lower())
    for o in objs:
        if o.category == "block" and any(c in o.description.lower() for c in sun):
            try:
                robot.grasp(o)
                robot.place_on(bowl)
            except PrimitiveError:
                pass
