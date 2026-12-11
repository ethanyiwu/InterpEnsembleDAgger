def program(robot):
    objects = robot.objects()
    basket = next(o for o in objects if o.category == "basket")
    sauces = ("sauce", "ketchup", "mustard", "mayonnaise", "mayo",
              "salsa", "pesto", "gravy", "aioli", "sriracha",
              "marinara", "dressing", "chutney")
    for obj in objects:
        name = (obj.category + " " + obj.description).lower()
        if obj is not basket and "soup" not in name:
            if any(s in name for s in sauces):
                robot.grasp(obj)
                robot.place_on(basket)
