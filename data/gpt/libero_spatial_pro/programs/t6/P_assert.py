def program(robot):
    objects = robot.objects()
    boxes = [o for o in objects if o.category == "cookie_box"]
    plates = [o for o in objects if o.category == "plate"]
    bowls = [o for o in objects
             if o.category == "bowl" and "black" in o.description.lower()]
    assert len(boxes) == 1 and len(plates) == 1 and bowls

    def distance(bowl):
        return math.hypot(bowl.pos[0] - boxes[0].pos[0],
                          bowl.pos[1] - boxes[0].pos[1])

    bowls.sort(key=distance)
    assert distance(bowls[0]) < 0.20
    assert all(distance(bowls[0]) < distance(b) for b in bowls[1:])

    robot.grasp(bowls[0])
    robot.place_on(plates[0])
