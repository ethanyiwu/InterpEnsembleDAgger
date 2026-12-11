def program(robot):
    objects = robot.objects()
    basket = max(
        (o for o in objects if o.category == "basket"),
        key=lambda o: o.size[0] * o.size[1]
    )
    for obj in objects:
        description = obj.description.lower()
        if "alphabet soup" in description or "tomato sauce" in description:
            robot.grasp(obj)
            robot.place_on(basket)
