def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects
                if "blue" in o.description.lower().split()
                and "bowl" in o.description.lower())
    for obj in objects:
        description = obj.description.lower()
        if "yellow" in description.split() and any(
            shape in description
            for shape in ("block", "cube", "cuboid", "brick", "rectangular prism")
        ):
            robot.grasp(obj)
            robot.place_on(bowl)
