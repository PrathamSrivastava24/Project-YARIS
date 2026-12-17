from pynput.keyboard import Key,Controller

from time import sleep

keyborad = Controller()

def volumeup():
    for i in range(5):
        keyborad.press(Key.media_volume_up)
        keyborad.release(Key.media_volume_up)
        sleep(0.1)
def volumedown():
       for i in range(5):
        keyborad.press(Key.media_volume_down)
        keyborad.release(Key.media_volume_down)
        sleep(0.1)

