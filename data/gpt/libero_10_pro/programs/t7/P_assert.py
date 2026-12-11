def program(robot):
    objects = robot.objects()
    baskets = [o for o in objects if o.category == "basket"]
    soups = [o for o in objects if o.description == "alphabet soup can"]
    cheeses = [o for o in objects if o.description == "cream cheese box"]
    assert len(baskets) == len(soups) == len(cheeses) == 1
    basket, soup, cheese = baskets[0], soups[0], cheeses[0]
    assert basket is not soup and basket is not cheese and soup is not cheese
    for obj in (soup, cheese):
        robot.grasp(obj)
        robot.place_on(basket)
