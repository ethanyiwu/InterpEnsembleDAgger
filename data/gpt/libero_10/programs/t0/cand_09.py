def program(robot):
    objects = robot.objects()
    basket = next(o for o in objects if o.category == "basket")
    for words in ({"alphabet", "soup"}, {"tomato", "sauce"}):
        target = next(o for o in objects
                      if words.issubset(o.description.lower().split()))
        robot.grasp(target)
        robot.place_on(basket)
