def program(robot):
    def find(keys, cat=None):
        objs = robot.objects()
        for o in objs:
            d = o.description.lower()
            if all(k in d for k in keys) and (cat is None or o.category == cat):
                return o
        return None

    def basket():
        b = find(["basket"])
        if b is None:
            b = next(o for o in robot.objects() if o.category == "basket")
        return b

    targets = [["alphabet", "soup"], ["cream", "cheese"]]
    for keys in targets:
        for attempt in range(3):
            obj = find(keys)
            if obj is None:
                break
            try:
                robot.grasp(obj)
                robot.place_on(basket())
                break
            except Exception:
                continue
