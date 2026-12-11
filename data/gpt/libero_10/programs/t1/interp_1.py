def program(robot):
    objects = robot.objects()
    basket = next(o for o in objects if o.category == "basket")
    cream_cheese = next(
        o for o in objects
        if o.category == "cream_cheese" or o.description == "cream cheese box"
    )
    butter = next(
        (o for o in objects
         if o.description.lower() in ("butter", "unwrapped butter", "butter itself")),
        None,
    )
    if butter is None:
        raise RuntimeError(
            "Unwrapped butter is unavailable; this API cannot remove packaging."
        )
    for obj in (cream_cheese, butter):
        robot.grasp(obj)
        robot.place_on(basket)
