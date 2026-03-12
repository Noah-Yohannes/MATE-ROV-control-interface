# to read button and gripper values from the joystick
import pygame
# to send characters depending on the read values to the arduino

pygame.joystick.init()
joysticks = [pygame.joystick.Joystick(x)
             for x in range(pygame.joystick.get_count())]


pygame.init()

# creating a variable that holdes the joystick connected to the pc
# in this way we are crating a joystick object pygame-library, joystick-module, Joystick-class
name = pygame.joystick.Joystick(0)
number = [name.get_numbuttons()]
#print("Joystick name:", name.get_name())
#print("Number of buttons: ", number)
# for
button_pressed = False

print("Number of axes:", pygame.joystick.Joystick(0).get_numaxes())
xxis = pygame.joystick.Joystick(0).get_axis(1)
print(xxis)


while True:
    for event in pygame.event.get():
        #event = pygame.event.get()
        h = pygame.joystick.Joystick(0).get_axis(0)
        if event == h:
            print("x-axis is calibrated by the following terminal", h)
        if pygame.joystick.Joystick(0).get_button(11) and not button_pressed:
            # the buttons numbering starts from  ,g0

            # 0 is the hanging click
            # 1 side touch

            print("Number 11")
            print(event)
            button_pressed = True
        elif pygame.joystick.Joystick(0).get_button(10) and not button_pressed:
            # the buttons numbering starts from  0

            # 0 is the hanging click
            # 1 side touch

            print("Number 10")
            print(event)
            button_pressed = True

        elif pygame.joystick.Joystick(0).get_button(9) and not button_pressed:
            # the buttons numbering starts from  0

            # 0 is the hanging click
            # 1 side touch

            print("Number 9")
            print(event)
            button_pressed = True

        elif pygame.joystick.Joystick(0).get_button(8) and not button_pressed:
            # the buttons numbering starts from  0

            # 0 is the hanging click
            # 1 side touch

            print("Number 8")
            print(event)
            button_pressed = True

        elif pygame.joystick.Joystick(0).get_button(7) and not button_pressed:
            # the buttons numbering starts from  0

            # 0 is the hanging click
            # 1 side touch

            print("Number 7")
            print(event)
            print("")
            button_pressed = True

        elif pygame.joystick.Joystick(0).get_button(6) and not button_pressed:
            # the buttons numbercing starts from  0

            # 0 is the hanging click
            # 1 side touch

            print("Number 6")
            print(event)
            print("")
            button_pressed = True

        elif pygame.joystick.Joystick(0).get_button(5) and not button_pressed:
            # the buttons numbercing starts from  0

            # 0 is the hanging click
            # 1 side touch

            print("Number 5")
            print(event)
            print("")
            button_pressed = True

        elif pygame.joystick.Joystick(0).get_button(4) and not button_pressed:
            # the buttons numbercing starts from  0

            # 0 is the hanging click
            # 1 side touch

            print("Number 4")
            print(event)
            print("")
            button_pressed = True

        elif pygame.joystick.Joystick(0).get_button(3) and not button_pressed:
            # the buttons numbercing starts from  0

            # 0 is the hanging click
            # 1 side touch

            print("Number 3")
            print(event)
            print("")
            button_pressed = True

        elif pygame.joystick.Joystick(0).get_button(2) and not button_pressed:
            # the buttons numbercing starts from  0

            # 0 is the hanging click
            # 1 side touch

            print("Number 2")
            print(event)
            print("")
            button_pressed = True

        elif pygame.joystick.Joystick(0).get_button(1) and not button_pressed:
            # the buttons numbercing starts from  0

            # 0 is the hanging click
            # 1 side touch

            print("Number 1")
            print(event)
            print("")
            button_pressed = True

        elif pygame.joystick.Joystick(0).get_button(0) and not button_pressed:
            # the buttons numbercing starts from  0

            # 0 is the hanging click
            # 1 side touch

            print("Number 0")
            print(event)
            print("")
            button_pressed = True

        if event.type == pygame.JOYAXISMOTION and not button_pressed:
            # read gripper movements
            # if event.axis == <index_of_gripper_axis>:

            print("I am inside the joystick ")
            x_axis = pygame.joystick.Joystick(0).get_axis(0)
            y_axis = pygame.joystick.Joystick(0).get_axis(1)
            z_axis = pygame.joystick.Joystick(0).get_axis(2)
            print("X-axis ", x_axis)
            print("Y-axis", y_axis)
            print("Z-axis", z_axis)
            button_pressed = True
      # resetting button_pressed to be false so that it will not endlessly press a button unless it is actaually pressed
      # because the clock cycle is so fast even for a short duration press it will read many times and thus print many times
        button_pressed = False
