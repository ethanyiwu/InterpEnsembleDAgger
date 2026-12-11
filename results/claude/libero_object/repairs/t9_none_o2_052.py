def program(robot):
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    keys = ("tomato", "ketchup", "bbq", "barbecue", "marinara", "pasta sauce", "salsa")
    targets = [o for o in objs
               if o is not basket and any(k in o.description.lower() for k in keys)]
    # place shorter items first so taller ones don't knock them out / get stacked on
    targets.sort(key=lambda o: o.size[2])
    bx, by, bz = basket.pos
    hx, hy = basket.size[0] / 2, basket.size[1] / 2
    offsets = [(0, 0), (0, hy * 0.45), (0, -hy * 0.45), (hx * 0.45, 0), (-hx * 0.45, 0)]

    def current(o):
        return next((c for c in robot.objects() if c.description == o.description), o)

    def inside(o):
        x, y, z = current(o).pos
        return abs(x - bx) < hx and abs(y - by) < hy and z < bz + basket.size[2]

    for i, o in enumerate(targets):
        for attempt in range(5):
            try:
                robot.grasp(current(o))
                if attempt == 0:
                    robot.place_on(basket)
                else:
                    dx, dy = offsets[(i + attempt) % len(offsets)]
                    robot.place_at(bx + dx, by + dy)
            except PrimitiveError:
                continue
            if inside(o):
                break
