def program(robot):
    keywords = ["juice", "milk", "cereal", "butter", "cream cheese", "yogurt",
                "coffee", "tea", "bread", "toast", "egg", "jam", "oat",
                "granola", "pancake", "waffle", "bagel", "muffin", "croissant"]
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    bx, by, _ = basket.pos
    hx, hy = basket.size[0] / 2, basket.size[1] / 2
    items = [o for o in objs if o is not basket
             and any(k in o.description.lower() for k in keywords)]
    # tall items first so flat items do not end up underneath and tip them out
    items.sort(key=lambda o: -o.size[2])
    offsets = [(-0.4 * hx, -0.4 * hy), (0.4 * hx, 0.4 * hy),
               (-0.4 * hx, 0.4 * hy), (0.4 * hx, -0.4 * hy), (0.0, 0.0)]

    def current(o):
        for c in robot.objects():
            if c.description == o.description:
                return c
        return o

    def inside(o):
        c = current(o)
        return abs(c.pos[0] - bx) < hx and abs(c.pos[1] - by) < hy

    for i, o in enumerate(items):
        ox, oy = offsets[i % len(offsets)]
        for attempt in range(4):
            try:
                robot.grasp(current(o))
                if attempt == 0:
                    robot.place_on(basket)
                else:
                    robot.place_at(bx + ox, by + oy)
            except PrimitiveError:
                continue
            if inside(o):
                break
