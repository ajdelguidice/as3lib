from __future__ import annotations
from as3lib import (as3state, ArgumentError, Array, Boolean, false, int, null,
                    Number, Object, String, true, uint, Vector)
from as3lib.flash.display import BitmapData, InteractiveObject, NativeWindow
from as3lib.flash.events import (Event, EventDispatcher, InvokeEvent,
                                 KeyboardEvent, MouseEvent)
from as3lib.flash.filesystem import File
from as3lib.flash.geom import Point
from as3lib.flash.ui import Keyboard, KeyLocation
from as3lib.helpers import printOnce, staticproperty
import sys
import platform


class _EventHelpers:
    def GetCharCode(keyCode, modifiers):
        # NOTE: All charCodes are based on the US_QWERTY layout. This is intentional
        # TODO: Using shiftPressed isn't always correct
        isShiftPressed = modifiers.shiftKey

        if keyCode == Keyboard.BACKSPACE:
            return uint(8)
        if keyCode == Keyboard.TAB:
            return uint(9)

        if keyCode == Keyboard.ENTER:
            return uint(13)

        if keyCode == Keyboard.COMMAND:
            ...  # TODO

        if keyCode == Keyboard.NUMPAD:
            ...  # TODO

        if keyCode == Keyboard.ESCAPE:
            return uint(27)

        if keyCode == Keyboard.SPACE:
            return uint(32)

        if keyCode == Keyboard.DELETE:
            return uint(127)

        if keyCode == Keyboard.NUMBER_0:
            if isShiftPressed:
                return uint(41)  # )
            return uint(48)  # 0
        if keyCode == Keyboard.NUMBER_1:
            if isShiftPressed:
                return uint(33)  # !
            return uint(49)  # 1
        if keyCode == Keyboard.NUMBER_2:
            if isShiftPressed:
                return uint(64)  # @
            return uint(50)  # 2
        if keyCode == Keyboard.NUMBER_3:
            if isShiftPressed:
                return uint(35)  # #
            return uint(51)  # 3
        if keyCode == Keyboard.NUMBER_4:
            if isShiftPressed:
                return uint(36)  # $
            return uint(52)  # 4
        if keyCode == Keyboard.NUMBER_5:
            if isShiftPressed:
                return uint(37)  # %
            return uint(53)  # 5
        if keyCode == Keyboard.NUMBER_6:
            if isShiftPressed:
                return uint(94)  # ^
            return uint(54)  # 6
        if keyCode == Keyboard.NUMBER_7:
            if isShiftPressed:
                return uint(38)  # &
            return uint(55)  # 7
        if keyCode == Keyboard.NUMBER_8:
            if isShiftPressed:
                return uint(42)  # *
            return uint(56)  # 8
        if keyCode == Keyboard.NUMBER_9:
            if isShiftPressed:
                return uint(40)  # (
            return uint(57)  # 9

        if keyCode == Keyboard.A:
            if isShiftPressed:
                return uint(65)  # A
            return uint(97)  # a
        if keyCode == Keyboard.B:
            if isShiftPressed:
                return uint(66)  # B
            return uint(98)  # b
        if keyCode == Keyboard.C:
            if isShiftPressed:
                return uint(67)  # C
            return uint(99)  # c
        if keyCode == Keyboard.D:
            if isShiftPressed:
                return uint(68)  # D
            return uint(100)  # d
        if keyCode == Keyboard.E:
            if isShiftPressed:
                return uint(69)  # E
            return uint(101)  # e
        if keyCode == Keyboard.F:
            if isShiftPressed:
                return uint(70)  # F
            return uint(102)  # f
        if keyCode == Keyboard.G:
            if isShiftPressed:
                return uint(71)  # G
            return uint(103)  # g
        if keyCode == Keyboard.H:
            if isShiftPressed:
                return uint(72)  # H
            return uint(104)  # h
        if keyCode == Keyboard.I:
            if isShiftPressed:
                return uint(73)  # I
            return uint(105)  # i
        if keyCode == Keyboard.J:
            if isShiftPressed:
                return uint(74)  # J
            return uint(106)  # j
        if keyCode == Keyboard.K:
            if isShiftPressed:
                return uint(75)  # K
            return uint(107)  # k
        if keyCode == Keyboard.L:
            if isShiftPressed:
                return uint(76)  # L
            return uint(108)  # l
        if keyCode == Keyboard.M:
            if isShiftPressed:
                return uint(77)  # M
            return uint(109)  # m
        if keyCode == Keyboard.N:
            if isShiftPressed:
                return uint(78)  # N
            return uint(110)  # n
        if keyCode == Keyboard.O:
            if isShiftPressed:
                return uint(79)  # O
            return uint(111)  # o
        if keyCode == Keyboard.P:
            if isShiftPressed:
                return uint(80)  # P
            return uint(112)  # p
        if keyCode == Keyboard.Q:
            if isShiftPressed:
                return uint(81)  # Q
            return uint(113)  # q
        if keyCode == Keyboard.R:
            if isShiftPressed:
                return uint(82)  # R
            return uint(114)  # r
        if keyCode == Keyboard.S:
            if isShiftPressed:
                return uint(83)  # S
            return uint(115)  # s
        if keyCode == Keyboard.T:
            if isShiftPressed:
                return uint(84)  # T
            return uint(116)  # t
        if keyCode == Keyboard.U:
            if isShiftPressed:
                return uint(85)  # U
            return uint(117)  # u
        if keyCode == Keyboard.V:
            if isShiftPressed:
                return uint(86)  # V
            return uint(118)  # v
        if keyCode == Keyboard.W:
            if isShiftPressed:
                return uint(87)  # W
            return uint(119)  # w
        if keyCode == Keyboard.X:
            if isShiftPressed:
                return uint(88)  # X
            return uint(120)  # x
        if keyCode == Keyboard.Y:
            if isShiftPressed:
                return uint(89)  # Y
            return uint(121)  # y
        if keyCode == Keyboard.Z:
            if isShiftPressed:
                return uint(90)  # Z
            return uint(122)  # z

        if keyCode == Keyboard.NUMPAD_0:
            return uint(48)
        if keyCode == Keyboard.NUMPAD_1:
            return uint(49)
        if keyCode == Keyboard.NUMPAD_2:
            return uint(50)
        if keyCode == Keyboard.NUMPAD_3:
            return uint(51)
        if keyCode == Keyboard.NUMPAD_4:
            return uint(52)
        if keyCode == Keyboard.NUMPAD_5:
            return uint(53)
        if keyCode == Keyboard.NUMPAD_6:
            return uint(54)
        if keyCode == Keyboard.NUMPAD_7:
            return uint(55)
        if keyCode == Keyboard.NUMPAD_8:
            return uint(56)
        if keyCode == Keyboard.NUMPAD_9:
            return uint(57)
        if keyCode == Keyboard.NUMPAD_MULTIPLY:
            return uint(42)
        if keyCode == Keyboard.NUMPAD_ADD:
            return uint(43)
        if keyCode == Keyboard.NUMPAD_ENTER:
            return uint(13)
        if keyCode == Keyboard.NUMPAD_SUBTRACT:
            return uint(45)
        if keyCode == Keyboard.NUMPAD_DECIMAL:
            return uint(46)
        if keyCode == Keyboard.NUMPAD_DIVIDE:
            return uint(47)

        if keyCode == Keyboard.SEMICOLON:
            if isShiftPressed:
                return uint(58)  # :
            return uint(59)  # ;
        if keyCode == Keyboard.EQUAL:
            if isShiftPressed:
                return uint(43)  # +
            return uint(61)  # =
        if keyCode == Keyboard.COMMA:
            if isShiftPressed:
                return uint(60)  # <
            return uint(44)  # ,
        if keyCode == Keyboard.MINUS:
            if isShiftPressed:
                return uint(95)  # _
            return uint(45)  # -
        if keyCode == Keyboard.PERIOD:
            if isShiftPressed:
                return uint(62)  # >
            return uint(46)  # .
        if keyCode == Keyboard.SLASH:
            if isShiftPressed:
                return uint(63)  # ?
            return uint(47)  # /
        if keyCode == Keyboard.BACKQUOTE:
            if isShiftPressed:
                return uint(126)  # ~
            return uint(96)  # `

        if keyCode == Keyboard.LEFTBRACKET:
            if isShiftPressed:
                return uint(123)  # {
            return uint(91)  # [
        if keyCode == Keyboard.BACKSLASH:
            if isShiftPressed:
                return uint(124)  # |
            return uint(92)  # \
        if keyCode == Keyboard.RIGHTBRACKET:
            if isShiftPressed:
                return uint(125)  # }
            return uint(93)  # ]
        if keyCode == Keyboard.QUOTE:
            if isShiftPressed:
                return uint(34)  # "
            return uint(39)  # '

        # TODO
        # RED = uint(0x01000000)
        # GREEN = uint(0x01000001)
        # YELLOW = uint(0x01000002)
        # BLUE = uint(0x01000003)
        # CHANNEL_UP = uint(0x01000004)
        # CHANNEL_DOWN = uint(0x01000005)
        # RECORD = uint(0x01000006)
        # PLAY = uint(0x01000007)
        # PAUSE = uint(0x01000008)
        # STOP = uint(0x01000009)
        # FAST_FORWARD = uint(0x0100000A)
        # REWIND = uint(0x0100000B)
        # SKIP_FORWARD = uint(0x0100000C)
        # SKIP_BACKWARD = uint(0x0100000D)
        # NEXT = uint(0x0100000E)
        # PREVIOUS = uint(0x0100000F)
        # LIVE = uint(0x01000010)
        # LAST = uint(0x01000011)
        # MENU = uint(0x01000012)
        # INFO = uint(0x01000013)
        # GUIDE = uint(0x01000014)
        # EXIT = uint(0x01000015)
        # BACK = uint(0x01000016)
        # AUDIO = uint(0x01000017)
        # SUBTITLE = uint(0x01000018)
        # DVR = uint(0x01000019)
        # VOD = uint(0x0100001A)
        # INPUT = uint(0x0100001B)
        # SETUP = uint(0x0100001C)
        # HELP = uint(0x0100001D)
        # MASTER_SHELL = uint(0x0100001E)
        # SEARCH = uint(0x0100001F)
        # PLAY_PAUSE = uint(0x01000020)

        # SHIFT
        # CONTROL
        # ALTERNATE
        # CAPS_LOCK
        # PAGE_UP
        # PAGE_DOWN
        # END
        # HOME
        # LEFT
        # UP
        # RIGHT
        # DOWN
        # INSERT
        # F1
        # F2
        # F3
        # F4
        # F5
        # F6
        # F7
        # F8
        # F9
        # F10
        # F11
        # F12
        # F13
        # F14
        # F15
        # NOTE: Ruffle does the same here for keys with no charCode
        return uint(0)

    def _ConstructKeyboardEvent(type, bubbles, cancelable, charCode, keyCode,
                                keyLocation, modifiers):
        return KeyboardEvent(type, bubbles, cancelable, charCode, keyCode,
                             keyLocation, modifiers.ctrlKey, modifiers.altKey,
                             modifiers.shiftKey, modifiers.controlKey,
                             modifiers.commandKey)

    def _ConstructMouseEvent(type, bubbles, cancelable, localX, localY,
                             relatedObject, buttonDown, delta, clickCount,
                             modifiers):
        return MouseEvent(type, bubbles, cancelable, localX, localY,
                          relatedObject, modifiers.ctrlKey, modifiers.altKey,
                          modifiers.shiftKey, buttonDown, delta,
                          modifiers.commandKey, modifiers.controlKey,
                          clickCount)


if as3state.toolkit == 'Tk':
    import tkinter

    if platform.system() == 'Darwin':
        # TODO: Ensure that this is actually correct
        class _TkMouse:
            LeftButton = 1
            MiddleButton = 3
            RightButton = 2
    else:
        class _TkMouse:
            LeftButton = 1
            MiddleButton = 2
            RightButton = 3

    class _EventKeys:
        shiftKey = false
        ctrlKey = false
        altKey = false
        controlKey = false
        commandKey = false

    class _ToolkitHelpers:
        def getTKAnchor(flashalign: str):
            if flashalign == 'B':
                return 's'
            if flashalign == 'BL':
                return 'sw'
            if flashalign == 'BR':
                return 'se'
            if flashalign == 'L':
                return 'w'
            if flashalign == 'R':
                return 'e'
            if flashalign == 'T':
                return 'n'
            if flashalign == 'TL':
                return 'nw'
            if flashalign == 'TR':
                return 'ne'

        def getFlashAnchor(anchor):
            ...

    class _ToolkitEvent:
        def GetKeyCode(event):
            # NOTE: Can't easily use keycode here because keycodes are
            #       platform specific. Using keysym, while incorrect for keyboards
            #       that aren't US_QWERTY, is still better than having a different
            #       conversion for each platform.
            # TODO: Make this work on all keyboard types. This will be a lot
            #       easier once tk is no longer used
            keysym_num = event.keysym_num
            if keysym_num == 65288:
                return Keyboard.BACKSPACE
            if keysym_num == 65289:
                return Keyboard.TAB

            if keysym_num == 65293:
                return Keyboard.ENTER
            if False:  # TODO
                return Keyboard.COMMAND
            if keysym_num in {65505, 65506}:
                return Keyboard.SHIFT
            if keysym_num in {65507, 65508}:
                return Keyboard.CONTROL
            if keysym_num in {65513, 65514}:
                return Keyboard.ALTERNATE

            if keysym_num == 65509:
                return Keyboard.CAPS_LOCK
            if False:  # TODO
                return Keyboard.NUMPAD

            if keysym_num == 65307:
                return Keyboard.ESCAPE
            if keysym_num == 32:
                return Keyboard.SPACE
            # PageUp or Numpad_PageUp
            if keysym_num in {65365, 65434}:
                return Keyboard.PAGE_UP
            # PageDown or Numpad_PageDown
            if keysym_num in {65366, 65435}:
                return Keyboard.PAGE_DOWN
            # End or Numpad_End
            if keysym_num in {65367, 65436}:
                return Keyboard.END
            # Home or Numpad_Home
            if keysym_num in {65360, 65429}:
                return Keyboard.HOME
            # Left or Numpad_Left
            if keysym_num in {65361, 65430}:
                return Keyboard.LEFT
            # Up or Numpad_Up
            if keysym_num in {65362, 65431}:
                return Keyboard.UP
            # Right or Numpad_Right
            if keysym_num in {65363, 65432}:
                return Keyboard.RIGHT
            # Down or Numpad_Down
            if keysym_num in {65364, 65433}:
                return Keyboard.DOWN

            # Insert or Numpad_Insert
            if keysym_num in {65379, 65438}:
                return Keyboard.INSERT
            # Delete or Numpad_Delete
            if keysym_num in {65535, 65439}:
                return Keyboard.DELETE

            if keysym_num in {41, 48}:  # ), 0
                return Keyboard.NUMBER_0
            if keysym_num in {33, 49}:  # !, 1
                return Keyboard.NUMBER_1
            if keysym_num in {64, 50}:  # @, 2
                return Keyboard.NUMBER_2
            if keysym_num in {35, 51}:  # #, 3
                return Keyboard.NUMBER_3
            if keysym_num in {36, 52}:  # $, 4
                return Keyboard.NUMBER_4
            if keysym_num in {37, 53}:  # %, 5
                return Keyboard.NUMBER_5
            if keysym_num in {94, 54}:  # ^, 6
                return Keyboard.NUMBER_6
            if keysym_num in {38, 55}:  # &, 7
                return Keyboard.NUMBER_7
            if keysym_num in {42, 56}:  # *, 8
                return Keyboard.NUMBER_8
            if keysym_num in {40, 57}:  # (, 9
                return Keyboard.NUMBER_9

            if keysym_num in {65, 97}:
                return Keyboard.A
            if keysym_num in {66, 98}:
                return Keyboard.B
            if keysym_num in {67, 99}:
                return Keyboard.C
            if keysym_num in {68, 100}:
                return Keyboard.D
            if keysym_num in {69, 101}:
                return Keyboard.E
            if keysym_num in {70, 102}:
                return Keyboard.F
            if keysym_num in {71, 103}:
                return Keyboard.G
            if keysym_num in {72, 104}:
                return Keyboard.H
            if keysym_num in {73, 105}:
                return Keyboard.I
            if keysym_num in {74, 106}:
                return Keyboard.J
            if keysym_num in {75, 107}:
                return Keyboard.K
            if keysym_num in {76, 108}:
                return Keyboard.L
            if keysym_num in {77, 109}:
                return Keyboard.M
            if keysym_num in {78, 110}:
                return Keyboard.N
            if keysym_num in {79, 111}:
                return Keyboard.O
            if keysym_num in {80, 112}:
                return Keyboard.P
            if keysym_num in {81, 113}:
                return Keyboard.Q
            if keysym_num in {82, 114}:
                return Keyboard.R
            if keysym_num in {83, 115}:
                return Keyboard.S
            if keysym_num in {84, 116}:
                return Keyboard.T
            if keysym_num in {85, 117}:
                return Keyboard.U
            if keysym_num in {86, 118}:
                return Keyboard.V
            if keysym_num in {87, 119}:
                return Keyboard.W
            if keysym_num in {88, 120}:
                return Keyboard.X
            if keysym_num in {89, 121}:
                return Keyboard.Y
            if keysym_num in {90, 122}:
                return Keyboard.Z

            if keysym_num == 65456:
                return Keyboard.NUMPAD_0
            if keysym_num == 65457:
                return Keyboard.NUMPAD_1
            if keysym_num == 65458:
                return Keyboard.NUMPAD_2
            if keysym_num == 65459:
                return Keyboard.NUMPAD_3
            if keysym_num == 65460:
                return Keyboard.NUMPAD_4
            if keysym_num == 65461:
                return Keyboard.NUMPAD_5
            if keysym_num == 65462:
                return Keyboard.NUMPAD_6
            if keysym_num == 65463:
                return Keyboard.NUMPAD_7
            if keysym_num == 65464:
                return Keyboard.NUMPAD_8
            if keysym_num == 65465:
                return Keyboard.NUMPAD_9
            if keysym_num == 65450:
                return Keyboard.NUMPAD_MULTIPLY
            if keysym_num == 65451:
                return Keyboard.NUMPAD_ADD
            if keysym_num == 65421:
                return Keyboard.NUMPAD_ENTER
            if keysym_num == 65453:
                return Keyboard.NUMPAD_SUBTRACT
            if keysym_num == 65454:
                return Keyboard.NUMPAD_DECIMAL
            if keysym_num == 65455:
                return Keyboard.NUMPAD_DIVIDE

            if keysym_num == 65470:
                return Keyboard.F1
            if keysym_num == 65471:
                return Keyboard.F2
            if keysym_num == 65472:
                return Keyboard.F3
            if keysym_num == 65473:
                return Keyboard.F4
            if keysym_num == 65474:
                return Keyboard.F5
            if keysym_num == 65475:
                return Keyboard.F6
            if keysym_num == 65476:
                return Keyboard.F7
            if keysym_num == 65477:
                return Keyboard.F8
            if keysym_num == 65478:
                return Keyboard.F9
            if keysym_num == 65479:
                return Keyboard.F10
            if keysym_num == 65480:
                return Keyboard.F11
            if keysym_num == 65481:
                return Keyboard.F12
            if False:  # TODO
                return Keyboard.F13
            if False:  # TODO
                return Keyboard.F14
            if False:  # TODO
                return Keyboard.F15

            if keysym_num == 65407:
                return uint(144)

            if keysym_num in {59, 58}:  # ;, :
                return Keyboard.SEMICOLON
            if keysym_num in {61, 43}:  # =, +
                return Keyboard.EQUAL
            if keysym_num in {44, 60}:  # ,, <
                return Keyboard.COMMA
            if keysym_num in {45, 95}:  # -, _
                return Keyboard.MINUS
            if keysym_num in {46, 62}:  # ., >
                return Keyboard.PERIOD
            if keysym_num in {47, 63}:  # /, ?
                return Keyboard.SLASH
            if keysym_num in {96, 126}:  # `, ~
                return Keyboard.BACKQUOTE

            if keysym_num in {91, 123}:  # [, {
                return Keyboard.LEFTBRACKET
            if keysym_num in {92, 124}:  # \, |
                return Keyboard.BACKSLASH
            if keysym_num in {93, 125}:  # ], }
                return Keyboard.RIGHTBRACKET
            if keysym_num in {39, 34}:  # ', "
                return Keyboard.QUOTE

            # TODO
            '''
            RED = uint(0x01000000)
            GREEN = uint(0x01000001)
            YELLOW = uint(0x01000002)
            BLUE = uint(0x01000003)
            CHANNEL_UP = uint(0x01000004)
            CHANNEL_DOWN = uint(0x01000005)
            RECORD = uint(0x01000006)
            PLAY = uint(0x01000007)
            PAUSE = uint(0x01000008)
            STOP = uint(0x01000009)
            FAST_FORWARD = uint(0x0100000A)
            REWIND = uint(0x0100000B)
            SKIP_FORWARD = uint(0x0100000C)
            SKIP_BACKWARD = uint(0x0100000D)
            NEXT = uint(0x0100000E)
            PREVIOUS = uint(0x0100000F)
            LIVE = uint(0x01000010)
            LAST = uint(0x01000011)
            MENU = uint(0x01000012)
            INFO = uint(0x01000013)
            GUIDE = uint(0x01000014)
            EXIT = uint(0x01000015)
            BACK = uint(0x01000016)
            AUDIO = uint(0x01000017)
            SUBTITLE = uint(0x01000018)
            DVR = uint(0x01000019)
            VOD = uint(0x0100001A)
            INPUT = uint(0x0100001B)
            SETUP = uint(0x0100001C)
            HELP = uint(0x0100001D)
            MASTER_SHELL = uint(0x0100001E)
            SEARCH = uint(0x0100001F)
            PLAY_PAUSE = uint(0x01000020)
            '''

            # Unknown keys get 0
            # TODO: Determine what flash player does here
            return uint(0)

        def GetKeyboardEvent(event):
            # TODO
            keyCode = _ToolkitEvent.GetKeyCode(event)

            _EventKeys.ctrlKey = false  # TODO

            _EventKeys.altKey = false  # TODO

            _EventKeys.controlKey = false  # TODO

            _EventKeys.commandKey = false  # TODO

            _EventKeys.shiftKey = false  # TODO

            charCode = _EventHelpers.GetCharCode(keyCode, _EventKeys)

            keyLocation = KeyLocation.STANDARD  # TODO

            if event.type == tkinter.EventType.KeyPress:
                return _EventHelpers._ConstructKeyboardEvent(KeyboardEvent.KEY_DOWN, true, true, charCode, keyCode, keyLocation, _EventKeys)
            if event.type == tkinter.EventType.KeyRelease:
                return _EventHelpers._ConstructKeyboardEvent(KeyboardEvent.KEY_UP, true, false, charCode, keyCode, keyLocation, _EventKeys)

        def GetMouseButton(event):
            if event.num == _TkMouse.LeftButton:
                return MouseEvent.CLICK
            if event.num == _TkMouse.MiddleButton:
                return MouseEvent.MIDDLE_CLICK
            if event.num == _TkMouse.RightButton:
                return MouseEvent.RIGHT_CLICK

        def GetMouseEvent(event):
            localX = Number.NaN  # TODO
            localY = Number.NaN  # TODO
            relatedObject = null  # TODO
            buttonDown = false  # TODO
            delta = 0  # TODO
            clickCount = 0  # TODO

            if event.type == tkinter.EventType.ButtonPress:
                if event.num == _TkMouse.LeftButton:
                    return _EventHelpers._ConstructMouseEvent(MouseEvent.MOUSE_DOWN, true, false, localX, localY, relatedObject, buttonDown, delta, clickCount, _EventKeys)
                if event.num == _TkMouse.MiddleButton:
                    return _EventHelpers._ConstructMouseEvent(MouseEvent.MIDDLE_MOUSE_DOWN, true, false, localX, localY, relatedObject, buttonDown, delta, clickCount, _EventKeys)
                if event.num == _TkMouse.RightButton:
                    return _EventHelpers._ConstructMouseEvent(MouseEvent.RIGHT_MOUSE_DOWN, true, false, localX, localY, relatedObject, buttonDown, delta, clickCount, _EventKeys)
            if event.type == tkinter.EventType.ButtonRelease:
                if event.num == _TkMouse.LeftButton:
                    return _EventHelpers._ConstructMouseEvent(MouseEvent.MOUSE_UP, true, false, localX, localY, relatedObject, buttonDown, delta, clickCount, _EventKeys)
                if event.num == _TkMouse.MiddleButton:
                    return _EventHelpers._ConstructMouseEvent(MouseEvent.MIDDLE_MOUSE_UP, true, false, localX, localY, relatedObject, buttonDown, delta, clickCount, _EventKeys)
                if event.num == _TkMouse.RightButton:
                    return _EventHelpers._ConstructMouseEvent(MouseEvent.RIGHT_MOUSE_UP, true, false, localX, localY, relatedObject, buttonDown, delta, clickCount, _EventKeys)

    class _ToolkitApplication(tkinter.Tk):
        def __init__(self):
            super().__init__()
            self.withdraw()
            # self.bind_all('<KeyPress>', self._temp_handle_keys)

        def beginEventLoop(self):
            self.mainloop()

        def endEventLoop(self):
            self.destroy()

        def getCurrentModifiers(self):
            return _EventKeys

        def _temp_handle_keys(self, event):
            print(_ToolkitEvent.GetKeyCode(event))

    class _as3lib_AboutWindow:
        @property
        def isOpen(self):
            return self._isOpen

        def __init__(self):
            self._isOpen = False

        def open(self, *e):
            if self.isOpen:
                self.toplevel.lift()
                return

            self.toplevel = tkinter.Toplevel()
            self.toplevel.geometry('350x155')
            self.toplevel.resizable(False, False)
            self.toplevel.transient(as3state.nativeApplication._toolkitApplication)
            self.toplevel.bind('<Destroy>', self._close)
            self.label = tkinter.Label(self.toplevel, font=('TkTextFont', 9), anchor='w', justify='left', text=f'as3lib version: {as3state.__version__}\nReported flash version: {as3state.flashVersion}\nDebug mode: {as3state.as3DebugEnable}')
            self.label.place(x=7, y=9, anchor='nw')
            self.okButton = tkinter.Button(self.toplevel, text='OK', command=self.close)
            self.okButton.place(x=299, y=115, width=29, height=29, anchor='nw')
            self._isOpen = True

        def _close(self, *e):
            self._isOpen = False

        def close(self, *e):
            if self._isOpen:
                self.toplevel.destroy()
            self._close()

elif as3state.toolkit == 'Qt':
    printOnce('Warning: The Qt backend is considered experimental and is not yet at feature parity with the Tk/Tcl backend.')
    from PySide6.QtWidgets import QApplication, QLabel, QPushButton, QWidget
    from PySide6.QtGui import QFont
    from PySide6.QtCore import QEvent, Qt
    QtKey = Qt.Key
    QtKeyboardModifier = Qt.KeyboardModifier

    class _ToolkitEvent:
        def GetKeyCode(event: QEvent):
            isDarwin = as3state.platform == 'Darwin'
            QtKeycode = event.key()
            QtModifiers = event.modifiers()
            shiftPressed = QtModifiers % QtKeyboardModifier.ShiftModifier
            #
            # TODO: 16777227 (NUMPAD_5_ALTERNATE, Key.Key_Clear) does not fire an event on ruffle
            if QtModifiers & QtKeyboardModifier.KeypadModifier:
                # NOTE: Numpad alternates do not have a special keyCode
                if QtKeycode == QtKey.Key_0:
                    return Keyboard.NUMPAD_0
                if QtKeycode == QtKey.Key_1:
                    return Keyboard.NUMPAD_1
                if QtKeycode == QtKey.Key_2:
                    return Keyboard.NUMPAD_2
                if QtKeycode == QtKey.Key_3:
                    return Keyboard.NUMPAD_3
                if QtKeycode == QtKey.Key_4:
                    return Keyboard.NUMPAD_4
                if QtKeycode == QtKey.Key_5:
                    return Keyboard.NUMPAD_5
                if QtKeycode == QtKey.Key_6:
                    return Keyboard.NUMPAD_6
                if QtKeycode == QtKey.Key_7:
                    return Keyboard.NUMPAD_7
                if QtKeycode == QtKey.Key_8:
                    return Keyboard.NUMPAD_8
                if QtKeycode == QtKey.Key_9:
                    return Keyboard.NUMPAD_9
                if QtKeycode == QtKey.Key_Asterisk:
                    return Keyboard.NUMPAD_MULTIPLY
                if QtKeycode == QtKey.Key_Plus:
                    return Keyboard.NUMPAD_ADD
                if QtKeycode == QtKey.Key_Enter:
                    return Keyboard.NUMPAD_ENTER
                if QtKeycode == QtKey.Key_Minus:
                    return Keyboard.NUMPAD_SUBTRACT
                if QtKeycode == QtKey.Key_Period:
                    return Keyboard.NUMPAD_DECIMAL
                if QtKeycode == QtKey.Key_Slash:
                    return Keyboard.NUMPAD_DIVIDE

            if QtKeycode == QtKey.Key_Backspace:
                return Keyboard.BACKSPACE
            if QtKeycode == QtKey.Key_Tab:
                return Keyboard.TAB

            if QtKeycode == QtKey.Key_Enter:
                return Keyboard.ENTER
            # TODO: Other platforms
            if isDarwin and QtKeycode == QtKey.Key_Control:
                return Keyboard.COMMAND
            if QtKeycode == QtKey.Key_Shift:
                return Keyboard.SHIFT
            if isDarwin and QtKeycode == QtKey.Key_Meta or not isDarwin and QtKeycode == QtKey.Key_Control:
                return Keyboard.CONTROL
            if QtKeycode == QtKey.Key_Alt:
                return Keyboard.ALTERNATE

            if QtKeycode == QtKey.Key_CapsLock:
                return Keyboard.CAPS_LOCK
            # TODO
            if False:
                return Keyboard.NUMPAD

            if QtKeycode == QtKey.Key_Escape:
                return Keyboard.ESCAPE
            if QtKeycode == QtKey.Key_Space:
                return Keyboard.SPACE
            if QtKeycode == QtKey.Key_PageUp:
                return Keyboard.PAGE_UP
            if QtKeycode == QtKey.Key_PageDown:
                return Keyboard.PAGE_DOWN
            if QtKeycode == QtKey.Key_End:
                return Keyboard.END
            if QtKeycode == QtKey.Key_Home:
                return Keyboard.HOME
            if QtKeycode == QtKey.Key_Left:
                return Keyboard.LEFT
            if QtKeycode == QtKey.Key_Up:
                return Keyboard.UP
            if QtKeycode == QtKey.Key_Right:
                return Keyboard.RIGHT
            if QtKeycode == QtKey.Key_Down:
                return Keyboard.DOWN

            if QtKeycode == QtKey.Key_Insert:
                return Keyboard.INSERT
            if QtKeycode == QtKey.Key_Delete:
                return Keyboard.DELETE

            if not shiftPressed and QtKeycode == QtKey.Key_0 or shiftPressed and QtKeycode == QtKey.Key_ParenRight:
                return Keyboard.NUMBER_0
            if not shiftPressed and QtKeycode == QtKey.Key_1 or shiftPressed and QtKeycode == QtKey.Key_Exclam:
                return Keyboard.NUMBER_1
            if not shiftPressed and QtKeycode == QtKey.Key_2 or shiftPressed and QtKeycode == QtKey.Key_At:
                return Keyboard.NUMBER_2
            if not shiftPressed and QtKeycode == QtKey.Key_3 or shiftPressed and QtKeycode == QtKey.Key_NumberSign:
                return Keyboard.NUMBER_3
            if not shiftPressed and QtKeycode == QtKey.Key_4 or shiftPressed and QtKeycode == QtKey.Key_Dollar:
                return Keyboard.NUMBER_4
            if not shiftPressed and QtKeycode == QtKey.Key_5 or shiftPressed and QtKeycode == QtKey.Key_Percent:
                return Keyboard.NUMBER_5
            if not shiftPressed and QtKeycode == QtKey.Key_6 or shiftPressed and QtKeycode == QtKey.Key_AsciiCircum:
                return Keyboard.NUMBER_6
            if not shiftPressed and QtKeycode == QtKey.Key_7 or shiftPressed and QtKeycode == QtKey.Key_Ampersand:
                return Keyboard.NUMBER_7
            if not shiftPressed and QtKeycode == QtKey.Key_8 or shiftPressed and QtKeycode == QtKey.Key_Asterisk:
                return Keyboard.NUMBER_8
            if not shiftPressed and QtKeycode == QtKey.Key_9 or shiftPressed and QtKeycode == QtKey.Key_ParenLeft:
                return Keyboard.NUMBER_9

            if QtKeycode == QtKey.Key_A:
                return Keyboard.A
            if QtKeycode == QtKey.Key_B:
                return Keyboard.B
            if QtKeycode == QtKey.Key_C:
                return Keyboard.C
            if QtKeycode == QtKey.Key_D:
                return Keyboard.D
            if QtKeycode == QtKey.Key_E:
                return Keyboard.E
            if QtKeycode == QtKey.Key_F:
                return Keyboard.F
            if QtKeycode == QtKey.Key_G:
                return Keyboard.G
            if QtKeycode == QtKey.Key_H:
                return Keyboard.H
            if QtKeycode == QtKey.Key_I:
                return Keyboard.I
            if QtKeycode == QtKey.Key_J:
                return Keyboard.J
            if QtKeycode == QtKey.Key_K:
                return Keyboard.K
            if QtKeycode == QtKey.Key_L:
                return Keyboard.L
            if QtKeycode == QtKey.Key_M:
                return Keyboard.M
            if QtKeycode == QtKey.Key_N:
                return Keyboard.N
            if QtKeycode == QtKey.Key_O:
                return Keyboard.O
            if QtKeycode == QtKey.Key_P:
                return Keyboard.P
            if QtKeycode == QtKey.Key_Q:
                return Keyboard.Q
            if QtKeycode == QtKey.Key_R:
                return Keyboard.R
            if QtKeycode == QtKey.Key_S:
                return Keyboard.S
            if QtKeycode == QtKey.Key_T:
                return Keyboard.T
            if QtKeycode == QtKey.Key_U:
                return Keyboard.U
            if QtKeycode == QtKey.Key_V:
                return Keyboard.V
            if QtKeycode == QtKey.Key_W:
                return Keyboard.W
            if QtKeycode == QtKey.Key_X:
                return Keyboard.X
            if QtKeycode == QtKey.Key_Y:
                return Keyboard.Y
            if QtKeycode == QtKey.Key_Z:
                return Keyboard.Z

            if QtKeycode == QtKey.Key_F1:
                return Keyboard.F1
            if QtKeycode == QtKey.Key_F2:
                return Keyboard.F2
            if QtKeycode == QtKey.Key_F3:
                return Keyboard.F3
            if QtKeycode == QtKey.Key_F4:
                return Keyboard.F4
            if QtKeycode == QtKey.Key_F5:
                return Keyboard.F5
            if QtKeycode == QtKey.Key_F6:
                return Keyboard.F6
            if QtKeycode == QtKey.Key_F7:
                return Keyboard.F7
            if QtKeycode == QtKey.Key_F8:
                return Keyboard.F8
            if QtKeycode == QtKey.Key_F9:
                return Keyboard.F9
            if QtKeycode == QtKey.Key_F10:
                return Keyboard.F10
            if QtKeycode == QtKey.Key_F11:
                return Keyboard.F11
            if QtKeycode == QtKey.Key_F12:
                return Keyboard.F12
            if QtKeycode == QtKey.Key_F13:
                return Keyboard.F13
            if QtKeycode == QtKey.Key_F14:
                return Keyboard.F14
            if QtKeycode == QtKey.Key_F15:
                return Keyboard.F15

            if QtKeycode == QtKey.Key_NumLock:
                return uint(144)

            if QtKeycode in {QtKey.Key_Semicolon, QtKey.Key_Colon}:
                return Keyboard.SEMICOLON
            if QtKeycode in {QtKey.Key_Equal, QtKey.Key_Plus}:
                return Keyboard.EQUAL
            if QtKeycode in {QtKey.Key_Comma, QtKey.Key_Less}:
                return Keyboard.COMMA
            if QtKeycode in {QtKey.Key_Minus, QtKey.Key_Underscore}:
                return Keyboard.MINUS
            if QtKeycode in {QtKey.Key_Period, QtKey.Key_Greater}:
                return Keyboard.PERIOD
            if QtKeycode in {QtKey.Key_Slash, QtKey.Key_Question}:
                return Keyboard.SLASH
            if QtKeycode in {QtKey.Key_QuoteLeft, QtKey.Key_AsciiTilde}:
                return Keyboard.BACKQUOTE

            if QtKeycode in {QtKey.Key_BracketLeft, QtKey.Key_BraceLeft}:
                return Keyboard.LEFTBRACKET
            if QtKeycode in {QtKey.Key_Backslash, QtKey.Key_Bar}:
                return Keyboard.BACKSLASH
            if QtKeycode in {QtKey.Key_BracketRight, QtKey.Key_BraceRight}:
                return Keyboard.RIGHTBRACKET
            if QtKeycode in {QtKey.Key_Apostraphe, QtKey.Key_QuoteDbl}:
                return Keyboard.QUOTE

            if QtKeycode == QtKey.Key_Red:
                return Keyboard.RED
            if QtKeycode == QtKey.Key_Greem:
                return Keyboard.GREEN
            if QtKeycode == QtKey.Key_Yellow:
                return Keyboard.YELLOW
            if QtKeycode == QtKey.Key_Blue:
                return Keyboard.BLUE
            if QtKeycode == QtKey.Key_ChannelUp:
                return Keyboard.CHANNEL_UP
            if QtKeycode == QtKey.Key_ChannelDown:
                return Keyboard.CHANNEL_DOWN
            if QtKeycode == QtKey.Key_MediaRecord:
                return Keyboard.RECORD
            # TODO: Should this be Key.Key_Play instead?
            if QtKeycode == QtKey.Key_MediaPlay:
                return Keyboard.PLAY
            if QtKeycode == QtKey.Key_MediaPause:
                return Keyboard.PAUSE
            # TODO: Should this be Key.Key_Stop instead?
            if QtKeycode == QtKey.Key_MediaStop:
                return Keyboard.STOP
            # TODO
            # FAST_FORWARD = uint(0x0100000A)
            # REWIND = uint(0x0100000B)
            # SKIP_FORWARD = uint(0x0100000C)
            # SKIP_BACKWARD = uint(0x0100000D)
            # NEXT = uint(0x0100000E)
            # PREVIOUS = uint(0x0100000F)
            # LIVE = uint(0x01000010)
            # LAST = uint(0x01000011)
            # MENU = uint(0x01000012)
            if QtKeycode == QtKey.Key_Info:
                return Keyboard.INFO
            if QtKeycode == QtKey.Key_Guide:
                return Keyboard.GUIDE
            if QtKeycode == QtKey.Key_Exit:
                return Keyboard.EXIT
            # BACK = uint(0x01000016)
            # AUDIO = uint(0x01000017)
            if QtKeycode == QtKey.Key_Subtitle:
                return Keyboard.SUBTITLE
            # TODO
            # DVR = uint(0x01000019)
            # VOD = uint(0x0100001A)
            # INPUT = uint(0x0100001B)
            # SETUP = uint(0x0100001C)
            # HELP = uint(0x0100001D)
            # MASTER_SHELL = uint(0x0100001E)
            if QtKeycode == QtKey.Key_Search:
                return Keyboard.SEARCH
            if QtKeycode == QtKey.Key_MediaTogglePlayPause:
                return Keyboard.PLAY_PAUSE

            # Unknown keys get 0
            # TODO: Determine what flash player does here
            return uint(0)

        def GetModifiers(QtModifiers):
            modifiers = Object()
            isDarwin = as3state.platform == 'Darwin'

            modifiers.shiftKey = Boolean(QtModifiers & QtKeyboardModifier.ShiftModifier)

            # Darwin: Ctrl or Command, Other: Ctrl
            if isDarwin:
                modifiers.ctrlKey = Boolean(QtModifiers & QtKeyboardModifier.ControlModifier) or Boolean(QtModifiers & QtKeyboardModifier.MetaModifier)
            else:
                modifiers.ctrlKey = Boolean(QtModifiers & QtKeyboardModifier.ControlModifier)

            # Not Darwin: Alt
            if isDarwin:
                modifiers.altKey = false
            else:
                modifiers.altKey = Boolean(QtModifiers & QtKeyboardModifier.AltModifier)

            if isDarwin:
                modifiers.controlKey = Boolean(QtModifiers & QtKeyboardModifier.MetaModifier)
            else:
                modifiers.controlKey = Boolean(QtModifiers & QtKeyboardModifier.ControlModifier)

            # Darwin only: Command
            if isDarwin:
                modifiers.commandKey = Boolean(QtModifiers & QtKeyboardModifier.ControlModifier)
            else:
                modifiers.commandKey = false

            return modifiers

        def GetKeyboardEvent(event: QEvent):
            QtEventType = event.type()
            QtModifiers = event.modifiers()

            modifiers = _ToolkitEvent.GetModifiers(QtModifiers)

            keyCode = _ToolkitEvent.GetKeyCode(event)

            if keyCode == 0:
                # TODO
                return

            charCode = _EventHelpers.GetCharCode(keyCode, modifiers)

            if False:  # TODO
                keyLocation = KeyLocation.LEFT
            elif False:  # TODO
                keyLocation = KeyLocation.RIGHT
            elif QtModifiers & QtKeyboardModifier.KeypadModifier:
                keyLocation = KeyLocation.NUM_PAD
            elif False:  # TODO
                keyLocation = KeyLocation.D_PAD
            else:
                keyLocation = KeyLocation.STANDARD

            if QtEventType == 6:
                return _EventHelpers._ConstructKeyboardEvent(KeyboardEvent.KEY_DOWN, true, true, charCode, keyCode, keyLocation, modifiers)
            if QtEventType == 7:
                return _EventHelpers._ConstructKeyboardEvent(KeyboardEvent.KEY_UP, true, false, charCode, keyCode, keyLocation, modifiers)

        def GetMouseEvent(event: QEvent):
            # TODO: MouseEvent.CLICK
            # TODO: MouseEvent.CONTEXT_MENU
            # TODO: MouseEvent.DOUBLE_CLICK
            # TODO: MouseEvent.MIDDLE_CLICK
            # TODO: MouseEvent.MOUSE_MOVE
            # TODO: MouseEvent.MOUSE_OUT
            # TODO: MouseEvent.MOUSE_OVER
            # TODO: MouseEvent.RELEASE_OUTSIDE
            # TODO: MouseEvent.RIGHT_CLICK
            # TODO: MouseEvent.ROLL_OUT
            # TODO: MouseEvent.ROLL_OVER

            QtEventType = event.type()
            QtModifiers = event.modifiers()
            QtButton = event.button()

            modifiers = _ToolkitEvent.GetModifiers(QtModifiers)

            eventType = null
            bubbles = true
            cancelable = false
            # NOTE: If the event is comming from a widget, event.position() is
            #       a QPointF of the localX and localY
            QtPosition = event.position()
            localX = Number(QtPosition.x())
            localY = Number(QtPosition.y())

            relatedObject = null  # TODO: Only used for MOUSE_OUT, MOUSE_OVER, ROLL_OUT, and ROLL_OVER
            delta = 0

            # How many clicks into a milticlick sequence is this event.
            # Incremented after a CLICK event.
            # NOTE: Only for CONTEXT_MENU, MIDDLE_MOUSE_DOWN, MIDDLE_MOUSE_UP,
            #       MOUSE_DOWN, MOUSE_UP, RELEASE_OUTSIDE, RIGHT_MOUSE_DOWN,
            #       RIGHT_MOUSE_UP. Starts at 1 for these, others are always
            #       zero. This is reset if interrupted or if a certain amount
            #       of time has passed between clicks (probably determined
            #       using NativeApplication.timeSinceLastUserInput)
            clickCount = 0

            # If primary button is pressed
            # NOTE: Always false for CLICK, DOUBLE_CLICK, MIDDLE_CLICK, RIGHT_CLICK, RELEASE_OUTSIDE
            buttonDown = Boolean(event.buttons() & Qt.MouseButton.LeftButton)

            # ButtonDown
            # NOTE: QtEventType == 4 is Qt's doubleClick but flash handles it
            #       differently so treat it like a regular click and have
            #       special handling elsewhere. (Qt replaces MouseDown with
            #       the double click type, flash dispatches it after MouseUp
            #       instead of the CLICK event)
            if QtEventType in {2, 4}:
                clickCount = 1  # TODO
                if QtButton == Qt.MouseButton.LeftButton:
                    eventType = MouseEvent.MOUSE_DOWN
                elif QtButton == Qt.MouseButton.MiddleButton:
                    eventType = MouseEvent.MIDDLE_MOUSE_DOWN
                elif QtButton == Qt.MouseButton.RightButton:
                    eventType = MouseEvent.RIGHT_MOUSE_DOWN
            # ButtonUp
            elif QtEventType == 3:
                clickCount = 1  # TODO
                if QtButton == Qt.MouseButton.LeftButton:
                    eventType = MouseEvent.MOUSE_UP
                elif QtButton == Qt.MouseButton.MiddleButton:
                    eventType = MouseEvent.MIDDLE_MOUSE_UP
                elif QtButton == Qt.MouseButton.RightButton:
                    eventType = MouseEvent.RIGHT_MOUSE_UP
                '''
                # TODO: Make an actual check for this
                #       I'm pretty sure this check is supposed to be based on movement
                # TODO: This likely shouldn't be handled here as the documentation says
                #       "Any number of other mouse events can occur at any time between
                #        the mouseDown or mouseUp events; the click event still occurs."
                if 'previousEvent_relatedObject' is relatedObject:  # NOQA
                    # TODO: Check if this is correct
                    # TODO: These events should happen directly after the *UP event
                    #       Uncomment these when multiple events can be returned
                    if QtButton == Qt.MouseButton.LeftButton:
                        # TODO: Make sure relatedObject is the right place to get doubleClickEnabled from
                        if clickCount == 2 and relatedObject.doubleClickEnabled:
                            #eventType = MouseEvent.DOUBLE_CLICK
                        else:
                            #eventType = MouseEvent.CLICK
                        ...
                    elif QtButton == Qt.MouseButton.MiddleButton:
                        #eventType = MouseEvent.MIDDLE_CLICK
                        ...
                    elif QtButton == Qt.MouseButton.RightButton:
                        #eventType = MouseEvent.RIGHT_CLICK
                        ...
                '''
            # QWheelEvent
            elif QtEventType == 31:
                QtEventInverted = event.inverted()  # False for QtScrollBegin and QtScrollEnd, True for QtScrollUpdate
                VScrollAngleDelta = event.angleDelta().y()

                eventType = MouseEvent.MOUSE_WHEEL

                # TODO: Make sure this is correct
                if QtEventInverted:
                    delta = VScrollAngleDelta * -1
                else:
                    delta = VScrollAngleDelta

            return _EventHelpers._ConstructMouseEvent(eventType, bubbles, cancelable, localX, localY, relatedObject, buttonDown, delta, clickCount, modifiers)

    class _ToolkitApplication(QApplication):
        # NOTE: Investigate QApplication.closeAllWindows()
        # NOTE: QApplication could probably be implemented manually by using QEventLoop
        def __init__(self):
            super().__init__([])

        def beginEventLoop(self):
            self.exec()

        def endEventLoop(self):
            # NOTE: Exit returns a status code
            self.exit()

        def getCurrentModifiers(self):
            return _ToolkitEvent.GetModifiers(self.queryKeyboardModifiers())

    class _as3lib_AboutWindow(QWidget):
        @property
        def isOpen(self):
            return self.isVisible()

        def __init__(self):
            # TODO: investigate QStyle
            super().__init__()

            self.setFixedSize(350, 155)
            self.setWindowTitle('About as3lib')

            self.message = QLabel(self)
            self.message.setGeometry(5, 5, 340, 110)
            self.message.setText(f'as3lib version: {as3state.__version__}\nReported flash version: {as3state.flashVersion}\nDebug mode: {as3state.as3DebugEnable}')
            self.message.setAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignTop)
            self.message.setFont(QFont('default', 10))

            self.okbutton = QPushButton(self)
            self.okbutton.setGeometry(299, 115, 29, 29)
            self.okbutton.setText('Ok')
            self.okbutton.nextCheckState = self.close

        def open(self, *e):
            if self.isOpen:
                # TODO
                # self.toplevel.lift()
                return

            self.show()

        def close(self):
            QWidget.hide(self)

else:
    raise NotImplementedError(f'Toolkit "{as3state.toolkit}"')


# Interfaces
class IFilePromise:
    ...


# Classes
class Clipboard(Object):
    ...


class ClipboardFormats(Object):
    BITMAP_FORMAT = String('air:bitmap')
    FILE_LIST_FORMAT = String('air:file list')
    FILE_PROMISE_LIST_FORMAT = String('air:file promise list')
    HTML_FORMAT = String('air:html')
    RICH_TEXT_FORMAT = String('air:rtf')
    TEXT_FORMAT = String('air:text')
    URL_FORMAT = String('air:url')


class ClipboardTransferMode(Object):
    CLONE_ONLY = String('cloneOnly')
    CLONE_PREFERRED = String('clonePreferred')
    ORIGINAL_ONLY = String('originalOnly')
    ORIGINAL_PREFERRED = String('originalPreferred')


class Icon(EventDispatcher):
    @property
    def bitmaps(self):
        return self._bitmaps

    @bitmaps.setter
    def bitmaps(self, value):
        if not isinstance(value, Array):
            raise  # TODO: Array type cast
        self._bitmaps = value

    def __init__(self, target = null):
        super().__init__(target)
        self._bitmaps = Array()



class InteractiveIcon(Icon):
    @property
    def bitmaps(self):
        return self._bitmaps

    @bitmaps.setter
    def bitmaps(self, value):
        if not isinstance(value, Array):
            raise  # TODO: Array type cast
        self._bitmaps = value

    @property
    def height(self):
        raise NotImplementedError

    @property
    def width(self):
        raise NotImplementedError


class DockIcon(InteractiveIcon):
    ...


class SystemTrayIcon(InteractiveIcon):
    MAX_TIP_LENGTH = Number(63)
    ...


class InvokeEventReason(Object):
    LOGIN = String('login')
    NOTIFICATION = String('notification')
    OPEN_URL = String('openUrl')
    STANDARD = String('standard')


class NativeApplication(EventDispatcher):
    # TODO: Event.ACTIVATE
    # TODO: Event.EXITING
    # TODO: Event.INVOKE
    # TODO: Event.NETWORK_CHANGE
    # TODO: Event.SUSPEND
    # TODO: Event.USER_IDLE
    # TODO: Event.USER_PRESENT

    # These events seem to originate from the NativeApplication and then make
    # their way down to other things.
    # TODO: Event.KEY_DOWN
    # TODO: Event.KEY_UP

    @property
    def activeWindow(self):
        raise NotImplementedError

    @property
    def applicationDescription(self):
        raise NotImplementedError

    @property
    def applicationID(self):
        raise NotImplementedError

    @property
    def autoExit(self):
        return self._autoExit

    @autoExit.setter
    def autoExit(self, value):
        self._autoExit = Boolean(value)

    @property
    def executeInBackground(self):
        return self._execInBackground

    @executeInBackground.setter
    def executeInBackground(self, value):
        raise NotImplementedError

    @property
    def icon(self):
        raise NotImplementedError

    @property
    def idleThreshold(self):
        return self._idleThreshold

    @idleThreshold.setter
    def idleThreshold(self, value):
        value = int(value)
        if value < 5 or value > 86400:
            raise ArgumentError('value must be between 5 and 86400 (inclusive).')
        self._idleThreshold = value

    @property
    def isCompiledAOT(self):
        # Only returns true on iOS
        return false

    @property
    def menu(self):
        raise NotImplementedError

    @menu.setter
    def menu(self, value):
        raise NotImplementedError

    @staticproperty
    def nativeApplication(cls):
        return as3state.nativeApplication

    @property
    def openedWindows(self):
        return Array(*self._openedWindows.values())

    @property
    def publisherID(self):
        raise NotImplementedError

    @property
    def runtimePatchLevel(self):
        raise NotImplementedError

    @property
    def runtimeVersion(self):
        raise NotImplementedError

    @property
    def startAtLogin(self):
        raise NotImplementedError

    @startAtLogin.setter
    def startAtLogin(self, value):
        raise NotImplementedError

    @property
    def supportsDefaultApplication(self):
        raise NotImplementedError

    @property
    def supportsDockIcon(self):
        raise NotImplementedError

    @property
    def supportsMenu(self):
        raise NotImplementedError

    @property
    def supportsStartAtLogin(self):
        raise NotImplementedError

    @property
    def supportsSystemTrayIcon(self):
        raise NotImplementedError

    @property
    def systemIdleMode(self):
        raise NotImplementedError

    @systemIdleMode.setter
    def systemIdleMode(self, value):
        raise NotImplementedError

    @property
    def timeSinceLastUserInput(self):
        raise NotImplementedError

    def __new__(cls):
        # This class is a singleton
        if as3state.nativeApplication is None:
            return super().__new__(cls)
        # TODO: Ensure that raising is the right thing to do
        raise

    def __init__(self):
        super().__init__()
        self._autoExit = true
        self._execInBackground = false
        self._idleThreshold = int(300)

        # NOTE: Using a dictionary is fine here because the public property is
        #       readonly
        self._openedWindows = {}

        self._timeSinceUserInput = int(0)

        self._toolkitApplication = _ToolkitApplication()
        self._aboutwindow = _as3lib_AboutWindow()

    def activate(self, window=null):
        raise NotImplementedError

    def addEventListener(self, type: String, listener: callable,
                         useCapture: Boolean = false, priority: int = 0,
                         useWeakReference: Boolean = false):
        # TODO: This is overriden. Figure out what it does differently
        super().addEventListener(type, listener, useCapture, priority, useWeakReference)

    def clear(self):
        raise NotImplementedError

    def copy(self):
        raise NotImplementedError

    def cut(self):
        raise NotImplementedError

    def dispatchEvent(self, event):
        # TODO: This is overriden. Figure out what it does differently
        super().dispatchEvent(event)

    def exit(self, errorCode: int = 0):
        # TODO: Make sure this is accurate
        # TODO: Allow finishing current events before executing this one
        # NOTE: This will not work properly until everything is using NativeWindow
        exitPrevented = false
        for i in self._openedWindows.values():
            if not isinstance(i, NativeWindow):
                # Skip this for non NativeWindow windows (ex: interface_tk.itk_window)
                continue

            e = Event(Event.CLOSING, false, true)
            i.dispatchEvent(e)
            if e.isDefaultPrevented():
                exitPrevented = true
                break
        if not exitPrevented:
            for i in self._openedWindows.copy().values():
                i.close()

        self._toolkitApplication.endEventLoop()
        sys.exit(int(errorCode))

    def getDefaultApplication(self, extension):
        raise NotImplementedError

    def isSetAsDefaultApplication(self, extension):
        # TODO: Stub
        return false

    def paste(self):
        raise NotImplementedError

    def removeAsDefaultApplication(self, extension):
        raise NotImplementedError

    def removeEventListener(self, type, listener, useCapture=False):
        raise NotImplementedError

    def selectAll(self):
        raise NotImplementedError

    def setAsDefaultApplication(self, extension):
        raise NotImplementedError

    def _invokeApplication(self):
        # TODO: do this when application starts
        self.dispatchEvent(InvokeEvent(Event.INVOKE, false, false, File(as3state.appdatadirectory), sys.argv, InvokeEventReason.STANDARD))

    def _addWindow(self, id, window):
        # Temporary internal function to add a window to openedWindows
        self._openedWindows[id] = window

    def _removeWindow(self, id):
        # TODO: This does not work properly with Qt (likely because
        #       QApplication already handles this)
        del self._openedWindows[id]
        if self.autoExit and not self.openedWindows.length:
            e = Event(Event.EXITING, false, true)
            self.dispatchEvent(e)

            # Canceling this event prevents the application from closing
            if not e.isDefaultPrevented():
                self.exit()


class NativeDragActions(Object):
    COPY = String('copy')
    LINK = String('link')
    MOVE = String('move')
    NONE = String('none')


class NativeDragManager(Object):
    _dragInitiator = null

    @staticproperty
    def dragInitiator(cls) -> InteractiveObject:
        return cls._dragInitiator

    @staticproperty
    def dropAction(cls):
        return cls._dropAction

    @dropAction.setter
    def dropAction(cls):
        cls._dropAction = String(cls)

    @staticproperty
    def isDragging(cls) -> Boolean:
        return cls._isDragging

    @staticproperty
    def isSupported(cls):
        return true

    @staticmethod
    def acceptDragDrop(target: InteractiveObject):
        raise NotImplementedError

    @staticmethod
    def doDrag(dragInitiator: InteractiveObject, clipboard: Clipboard,
               dragImage: BitmapData = null, offset: Point = null,
               allowedActions: NativeDragOptions = null):
        raise NotImplementedError
        NativeDragManager._dragInitiator = dragInitiator


class NativeDragOptions(Object):
    @property
    def allowCopy(self):
        return self._allowCopy

    @allowCopy.setter
    def allowCopy(self, value):
        self._allowCopy = Boolean(value)

    @property
    def allowLink(self):
        return self._allowLink

    @allowLink.setter
    def allowLink(self, value):
        self._allowLink = Boolean(value)

    @property
    def allowMove(self):
        return self._allowMove

    @allowMove.setter
    def allowMove(self, value):
        self._allowMove = Boolean(value)

    def __init__(self):
        self.allowCopy = true
        self.allowLink = true
        self.allowMove = true

    def toString(self):
        raise NotImplementedError


class NativeProcess(EventDispatcher):
    @staticproperty
    def isSupported(self):
        raise NotImplementedError

    @property
    def running(self):
        raise NotImplementedError

    @property
    def standardError(self):
        raise NotImplementedError

    @property
    def standardInput(self):
        raise NotImplementedError

    @property
    def standardOutput(self):
        raise NotImplementedError

    def __init__(self):
        raise NotImplementedError

    def closeInput(self):
        raise NotImplementedError

    def exit(self, force: Boolean = false):
        raise NotImplementedError

    def start(self, info: NativeProcessStartupInfo):
        raise NotImplementedError


class NativeProcessStartupInfo(Object):
    @property
    def arguments(self):
        return self._arguments

    @arguments.setter
    def arguments(self, value):
        self._arguments = Vector[String](value)

    @property
    def executable(self):
        return self._executable

    @executable.setter
    def executable(self, value):
        if value is null:
            raise ArgumentError
        if not isinstance(value, File):
            value = File(value)
        if value.isDirectory or not value.exists:
            raise ArgumentError
        self._executable = value

    @property
    def workingDirectory(self):
        return self._workingDirectory

    @workingDirectory.setter
    def workingDirectory(self, value):
        if not isinstance(value, File):
            value = File(value)
        if not (value.isDirectory and value.exists):
            raise ArgumentError
        self._workingDirectory = value

    def __init__(self):
        self._arguments = null
        self._executable = null
        self._workingDirectory = null


class NotificationType(Object):
    CRITICAL = String('critical')
    INFORMATION = String('information')


class SystemIdleMode(Object):
    KEEP_AWAKE = String('keepAwake')
    NORMAL = String('normal')


class Updater(Object):
    @staticproperty
    def isSupported(cls):
        return false

    def __init__(self):
        raise NotImplementedError

    def update(self, airFile: File, version: String):
        raise NotImplementedError
