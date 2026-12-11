def program(robot):
    objs = robot.objects()

    def find(words):
        for o in objs:
            d = o.description.lower()
            if all(w in d for w in words):
                return o
        return None

    soup = find(["alphabet", "soup"])
    sauce = find(["tomato", "sauce"])
    items = [o for o in (soup, sauce) if o is not None]

    baskets = [o for o in objs if o.category == "basket"]
    if not baskets:
        container_words = ("basket", "bin", "box", "tray", "bowl", "crate", "container", "bucket")
        baskets = [o for o in objs if o not in items and
                   any(w in o.category.lower() or w in o.description.lower() for w in container_words)
                   and o.category not in ("cream_cheese",)]
        baskets = [o for o in baskets if "butter" not in o.description.lower()
                   and "cheese" not in o.description.lower()] or baskets

    if not baskets or not items:
        return

    cx = sum(o.pos[0] for o in items) / len(items)
    cy = sum(o.pos[1] for o in items) / len(items)
    target = min(baskets, key=lambda b: math.hypot(b.pos[0] - cx, b.pos[1] - cy))

    for it in items:
        for _ in range(3):
            try:
                robot.grasp(it)
                robot.place_on(target)
                break
            except PrimitiveError:
                continue
