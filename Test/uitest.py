import pygame
import sys
import imgui
from imgui.integrations.pygame import PygameRenderer
import OpenGL.GL as gl

#Imports
import time
import serial

#Serial port setup
SPort = serial.Serial('COM3', 115200, timeout=1)
time.sleep(2)
headers = ["PWM", "Analog", "Digital"]
#Pins matrix default
pins = [
    [False]*12,      # 12 PWM-capable pins, 2-13, 0 would be 2
    [False]*16,   # 16 analog pins, 0-15
    [False]*33   # remaining digital pins, 22-53, 0 would be 22
]


def refresh():
    a = 0
    for row in pins:
        label = str(headers[a])
        a = a + 1
        values = row[1:]
        if label == "PWM":
            if imgui.collapsing_header(label, flags=imgui.TREE_NODE_DEFAULT_OPEN)[0]:
                for i, val in enumerate(values):
                    color = (0.0, 1.0, 0.0) if val else (1.0, 0.0, 0.0)
                    imgui.text_colored(f"{label}[{i}]: {val}", *color)
        if label == "Analog":
            if imgui.collapsing_header(label, flags=imgui.TREE_NODE_DEFAULT_OPEN)[0]:
                for i, val in enumerate(values):
                    color = (0.0, 1.0, 0.0) if val else (1.0, 0.0, 0.0)
                    imgui.text_colored(f"{label}[{i}]: {val}", *color)
        if label == "Digital":
            if imgui.collapsing_header(label, flags=imgui.TREE_NODE_DEFAULT_OPEN)[0]:
                for i, val in enumerate(values):
                    color = (0.0, 1.0, 0.0) if val else (1.0, 0.0, 0.0)
                    imgui.text_colored(f"{label}[{i+22}]: {val}", *color)

def main():
    pygame.init()
    size = 200, 800
    screen = pygame.display.set_mode(size, pygame.DOUBLEBUF | pygame.OPENGL | pygame.RESIZABLE)

    imgui.create_context()
    impl = PygameRenderer()

    io = imgui.get_io()
    io.display_size = size

    show_custom_window = True

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit(0)
            impl.process_event(event)
        impl.process_inputs()

        imgui.new_frame()

        if imgui.begin_main_menu_bar():
            if imgui.begin_menu("File", True):
                clicked_quit, selected_quit = imgui.menu_item("Quit", "Cmd+Q", False, True)
                if clicked_quit:
                    sys.exit(0)
                imgui.end_menu()
            imgui.end_main_menu_bar()

        if SPort.in_waiting > 0:
            line = SPort.readline().decode('utf-8').strip()
            ltable = line.split(": ")
            # Analog
            if ltable[0] == "A":
                ltable.pop(0)
                pin = int(ltable[0])
                if int(ltable[1]) == 0:
                    pins[1][pin] = False
                    refresh()
                if int(ltable[1]) == 1:
                    pins[1][pin] = True
                    refresh()
            # Digital normal
            elif int(ltable[0]) > 21:
                pin = int(ltable[0])
                if int(ltable[1]) == 0:
                    pins[2][pin - 21] = False
                    print(pins)
                if int(ltable[1]) == 1:
                    pins[2][pin - 21] = True
                    print(pins)
            # PWM
            elif int(ltable[0]) < 14:
                pin = int(ltable[0])
                if int(ltable[1]) == 0:
                    pins[0][pin - 2] = False
                if int(ltable[1]) == 1:
                    pins[0][pin - 2] = True
        if show_custom_window:
            # make the next window fill the whole screen
            imgui.set_next_window_position(0, 0)
            imgui.set_next_window_size(*size)
            # optional: remove decorations for a fullscreen effect
            window_flags = imgui.WINDOW_NO_TITLE_BAR | imgui.WINDOW_NO_RESIZE | imgui.WINDOW_NO_MOVE

            is_expand, show_custom_window = imgui.begin("Custom window", True, flags=window_flags)
            if is_expand:
                refresh()
            imgui.end()

        # clear screen
        gl.glClearColor(1, 1, 1, 1)
        gl.glClear(gl.GL_COLOR_BUFFER_BIT)

        imgui.render()
        impl.render(imgui.get_draw_data())
        pygame.display.flip()

if __name__ == '__main__':
    main()

#Parser and inserter
while True:
    if SPort.in_waiting > 0:
        line = SPort.readline().decode('utf-8').strip()
        ltable = line.split(": ")
        #Analog
        if ltable[0] == "A":
            ltable.pop(0)
            pin = int(ltable[0])
            if int(ltable[1]) == 0:
                pins[1][pin] = False
                refresh()
            if int(ltable[1]) == 1:
                pins[1][pin] = True
                refresh()
        #Digital normal
        elif int(ltable[0]) > 21:
            pin = int(ltable[0])
            if int(ltable[1]) == 0:
                pins[2][pin-22] = False
                print(pins)
            if int(ltable[1]) == 1:
                pins[2][pin-22] = True
                print(pins)
        #PWM
        elif int(ltable[0]) < 14:
            pin = int(ltable[0])
            if int(ltable[1]) == 0:
                pins[0][pin-2] = False
            if int(ltable[1]) == 1:
                pins[0][pin-2] = True


