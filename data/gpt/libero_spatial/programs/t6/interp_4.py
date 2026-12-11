def program(robot):
    objects = robot.objects()
    box = next(o for o in objects
               if "cookie box" in (o.category + " " + o.description).lower().replace("_", " "))
    bowls = [o for o in objects if "black" in o.description.lower()
             and any(shape in (o.category + " " + o.description).lower()
                     for shape in ("bowl", "ramekin"))]
    bowl = min(bowls, key=lambda o: sum((o.pos[i] - box.pos[i]) ** 2 for i in range(3)))
    plate = next(o for o in objects if o.category.lower() == "plate")
    robot.grasp(bowl)
    robot.place_on(plate)
