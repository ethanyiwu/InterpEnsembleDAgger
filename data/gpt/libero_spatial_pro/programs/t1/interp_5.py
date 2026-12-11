def program(robot):
    objects = robot.objects()
    ramekin = next(o for o in objects if o.category == "ramekin")
    bowl = min(
        (o for o in objects
         if o.category == "bowl" and "black" in o.description.lower()),
        key=lambda o: (o.pos[0] - ramekin.pos[0]) ** 2
                    + (o.pos[1] - ramekin.pos[1]) ** 2,
    )
    plate = next(o for o in objects if o.category == "plate")
    margins = [(plate.size[i] - bowl.size[i]) / 2 for i in (0, 1)]
    if min(margins) < 0:
        raise ValueError("The plate cannot fully support the bowl.")
    x, y = [
        max(plate.pos[i] - margins[i],
            min(bowl.pos[i], plate.pos[i] + margins[i]))
        for i in (0, 1)
    ]
    if (x, y) != tuple(plate.pos[:2]):
        raise ValueError(
            "The API provides no off-center placement on a supporting object; "
            "place_at places on the table."
        )
    robot.grasp(bowl)
    robot.place_on(plate)
