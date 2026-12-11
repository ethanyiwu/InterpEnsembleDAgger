def program(robot):
    objects = robot.objects()
    basket = next(o for o in objects if o.category == "basket")

    for obj in objects:
        if obj is basket:
            continue
        text = (obj.category + " " + obj.description).lower().replace("_", " ")
        words = text.replace("-", " ").split()
        opened = any(w in words for w in ("open", "opened")) and "unopened" not in words
        shelf_stable = obj.category == "can" or any(
            s in text for s in ("canned", "shelf-stable", "shelf stable",
                               "uht", "aseptic", "powdered", "evaporated", "condensed")
        )
        perishable = any(s in text for s in (
            "milk", "cream", "cheese", "butter", "yogurt",
            "juice", "eggs", "raw meat", "chicken", "fish"
        )) and not any(s in text for s in ("peanut butter", "cocoa butter"))
        opened_food = opened and any(s in text for s in (
            "soup", "sauce", "beans", "jam", "mayonnaise"
        ))
        if "frozen" not in text and (
            (perishable and (opened or not shelf_stable)) or opened_food
        ):
            robot.grasp(obj)
            robot.place_on(basket)
