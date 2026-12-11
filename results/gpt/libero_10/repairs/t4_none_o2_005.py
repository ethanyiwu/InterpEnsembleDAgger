def program(robot):
    objects = robot.objects()
    plates = [obj for obj in objects if obj.category == "plate"]
    left = max(plates, key=lambda obj: obj.pos[1])
    right = min(plates, key=lambda obj: obj.pos[1])

    for name, plate in (("white mug", left), ("yellow and white mug", right)):
        for _ in range(3):
            mug = next(obj for obj in robot.objects()
                       if obj.category == "mug" and obj.description == name)
            robot.grasp(mug)
            robot.place_on(plate)

            placed = next(obj for obj in robot.objects()
                          if obj.category == "mug" and obj.description == name)
            x, y, z = placed.pos
            px, py, pz = plate.pos
            dx, dy, dz = plate.size
            if (abs(x - px) <= dx / 2 and abs(y - py) <= dy / 2
                    and z - placed.size[2] / 2 >= pz - dz / 4):
                break
