def program(robot):
    objs = robot.objects()
    # Prefer bowls described as black; fall back to any bowl
    candidates = [o for o in objs if "bowl" in o.description.lower() and "black" in o.description.lower()]
    if not candidates:
        candidates = [o for o in objs if o.category == "bowl"]
    # "Table center": the candidate nearest the table origin in the xy-plane
    bowl = sorted(candidates, key=lambda o: o.pos[0] ** 2 + o.pos[1] ** 2)[0]
    # Target plate: the largest plate by footprint
    plates = [o for o in objs if o.category == "plate" or "plate" in o.description.lower()]
    plate = max(plates, key=lambda o: o.size[0] * o.size[1])
    for attempt in range(3):
        try:
            robot.grasp(bowl)
            break
        except PrimitiveError:
            if attempt == 2:
                raise
    robot.place_on(plate)
