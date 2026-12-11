def program(robot):
    keywords = ["juice", "milk", "cereal", "butter", "cream cheese", "yogurt",
                "coffee", "tea", "bread", "toast", "egg", "jam", "oat",
                "granola", "pancake", "waffle", "bagel", "muffin", "croissant"]

    def find(desc):
        return next(o for o in robot.objects() if o.description == desc)

    def in_basket(desc):
        o, b = find(desc), next(x for x in robot.objects() if x.category == "basket")
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2 and
                abs(o.pos[1] - b.pos[1]) < b.size[1] / 2 and
                o.pos[2] > b.pos[2] - b.size[2] / 2)

    objs = robot.objects()
    descs = [o.description for o in objs if o.category != "basket"
             and any(k in o.description.lower() for k in keywords)]
    for _ in range(3):
        gx, gy, _ = robot.gripper_pos()
        todo = [d for d in descs if not in_basket(d)]
        if not todo:
            break
        todo.sort(key=lambda d: -find(d).size[2])
        for d in todo:
            for _ in range(3):
                if in_basket(d):
                    break
                try:
                    robot.grasp(find(d))
                    robot.place_on(next(x for x in robot.objects() if x.category == "basket"))
                except PrimitiveError:
                    continue
