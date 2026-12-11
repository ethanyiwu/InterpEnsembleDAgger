def program(robot):
    objects = robot.objects()
    basket = next(o for o in objects if o.category == "basket")
    breakfast = (
        "breakfast", "cereal", "oatmeal", "oats", "granola", "corn flakes",
        "egg", "eggs", "bacon", "sausage", "sausages", "bread", "toast",
        "bagel", "bagels", "croissant", "pancake", "waffle",
        "milk", "juice", "coffee", "tea", "yogurt", "yoghurt",
        "butter", "jam", "jelly", "marmalade", "honey", "maple syrup",
        "flour", "sugar", "banana", "apple", "orange", "berries",
        "strawberry", "strawberries", "blueberries", "avocado"
    )
    for obj in objects:
        description = " " + obj.description.lower().replace("-", " ") + " "
        if obj is not basket and any(" " + food + " " in description
                                     for food in breakfast):
            robot.grasp(obj)
            robot.place_on(basket)
