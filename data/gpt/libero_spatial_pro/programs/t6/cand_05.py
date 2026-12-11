def program(robot):
    objects = robot.objects()
    pairs = [(b, c) for b in objects for c in objects
             if b.category == "bowl" and "black" in b.description.lower()
             and c.category == "cookie_box"]
    bowl, box = sorted(
        pairs, key=lambda pair: math.hypot(
            pair[0].pos[0] - pair[1].pos[0],
            pair[0].pos[1] - pair[1].pos[1]))[0]
    plates = [o for o in objects if o.category == "plate"]
    plates.sort(key=lambda p: math.hypot(
        p.pos[0] - bowl.pos[0], p.pos[1] - bowl.pos[1]))
    robot.grasp(bowl)
    robot.place_on(plates[0])
