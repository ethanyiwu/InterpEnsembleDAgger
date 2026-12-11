def program(robot):
    objects = robot.objects()
    boxes = [o for o in objects if o.category == "cookie_box"]
    bowls = [o for o in objects
             if o.category == "bowl" and "black" in o.description.lower()]
    pairs = [(b, c) for b in bowls for c in boxes]
    bowl, _ = sorted(
        pairs,
        key=lambda pair: math.hypot(
            pair[0].pos[0] - pair[1].pos[0],
            pair[0].pos[1] - pair[1].pos[1])
    )[0]
    plates = [o for o in objects if o.category == "plate"]
    plates.sort(key=lambda p: math.hypot(
        p.pos[0] - bowl.pos[0], p.pos[1] - bowl.pos[1]))
    robot.grasp(bowl)
    robot.place_on(plates[0])
