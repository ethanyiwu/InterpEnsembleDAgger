def program(robot):
    objects = robot.objects()
    baskets = [o for o in objects if o.category == "basket"]
    cheeses = [o for o in objects
               if o.description.strip().lower() == "cream cheese box"]
    butters = [o for o in objects
               if o.description.strip().lower() in ("butter", "butter box")]

    assert len(baskets) == len(cheeses) == len(butters) == 1
    basket, cheese, butter = baskets[0], cheeses[0], butters[0]
    assert basket is not cheese and basket is not butter and cheese is not butter

    for obj in (cheese, butter):
        robot.grasp(obj)
        robot.place_on(basket)
