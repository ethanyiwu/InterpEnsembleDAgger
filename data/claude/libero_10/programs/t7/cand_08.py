def program(robot):
    objs = robot.objects()

    def words(o):
        return set(o.description.lower().replace("_", " ").split()) | {o.category.lower()}

    def best(required, preferred=()):
        cands = [o for o in objs if required <= words(o)]
        if not cands:
            return None
        return max(cands, key=lambda o: len(set(preferred) & words(o)))

    basket = next((o for o in objs if o.category == "basket"), None) or best({"basket"})
    soup = best({"soup"}, ("alphabet", "can"))
    cheese = next((o for o in objs if o.category == "cream_cheese"), None) or best({"cheese"}, ("cream", "box"))

    gx, gy, _ = robot.gripper_pos()
    items = [o for o in (soup, cheese) if o is not None]
    items.sort(key=lambda o: math.hypot(o.pos[0] - gx, o.pos[1] - gy))

    for item in items:
        for _ in range(3):
            try:
                robot.grasp(item)
            except Exception:
                continue
            robot.place_on(basket)
            break
