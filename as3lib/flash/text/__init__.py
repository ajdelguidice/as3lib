from __future__ import annotations
from as3lib import Array, as3state, Boolean, Class, false, null, Number, Object, String
from as3lib.flash.events import EventDispatcher
from as3lib.flash.display import DisplayObject, InteractiveObject
from . import engine, ime


class AntiAliasType(Object):
    ADVANCED = String('advanced')
    NORMAL = String('normal')


class AutoCapitalize(Object):
    ALL = String('all')
    NONE = String('none')
    SENTENCE = String('sentence')
    WORD = String('word')


class CSMSettings(Object):
    @property
    def fontSize(self):
        return self._fontSize

    @fontSize.setter
    def fontSize(self, value):
        self._fontSize = Number(value)

    @property
    def insideCutoff(self):
        return self._insideCutoff

    @insideCutoff.setter
    def insideCutoff(self, value):
        self._insideCutoff = Number(value)

    @property
    def outsideCutoff(self):
        return self._outsideCutoff

    @outsideCutoff.setter
    def outsideCutoff(self, value):
        self._outsideCutoff = Number(value)

    def __init__(self, fontSize: Number, insideCutoff: Number,
                 outsideCutoff: Number):
        self.fontSize = fontSize
        self.insideCutoff = insideCutoff
        self.outsideCutoff = outsideCutoff


class Font(Object):
    # TODO: Properties
    def __init__(self):
        # NOTE: From the swf files that I've seen, flash seems to register the font without a manual call to registerFont. I'm unsure if it is done here.
        Font.registerFont(self)

    @staticmethod
    def enumerateFonts(enumerateDeviceFonts: Boolean = false):
        if Boolean(enumerateDeviceFonts):
            raise NotImplementedError
        return Array(*as3state.globalFontList)

    def hasGlyphs(self, str: String):
        raise NotImplementedError

    @staticmethod
    def _checkFontExists(font: Class):
        # TODO: Make sure this is correct
        for f in as3state.globalFontList:
            if f.fontName == font.fontName and f.fontStyle == font.fontStyle and f.fontType == font.fontType:
                return True
        return False

    @staticmethod
    def registerFont(font: Class):
        # TODO: Make sure this is correct
        if not Font._checkFontExists(font):
            as3state.globalFontList.append(font)


class FontStyle(Object):
    BOLD = String('bold')
    BOLD_ITALIC = String('boldItalic')
    ITALIC = String('italic')
    REGULAR = String('regular')


class FontType(Object):
    DEVICE = String('device')
    EMBEDDED = String('embedded')
    EMBEDDED_CFF = String('embeddedCFF')


class GridFitType(Object):
    NONE = String('none')
    PIXEL = String('pixel')
    SUBPIXEL = String('subpixel')


class ReturnKeyLabel(Object):
    DEFAULT = String('default')
    DONE = String('done')
    GO = String('go')
    NEXT = String('next')
    SEARCH = String('search')


class SoftKeyboardType(Object):
    CONTACT = String('contact')
    DECIMAL = String('decimal')
    DEFAULT = String('default')
    EMAIL = String('email')
    NUMBER = String('number')
    PHONE = String('phone')
    PUNCTUATION = String('punctuation')
    URL = String('url')


class StageText(EventDispatcher):
    ...


class StageTextClearButtonMode(Object):
    ALWAYS = String('always')
    NEVER = String('never')
    UNLESS_EDITING = String('unlessEditing')
    WHILE_EDITING = String('whileEditing')


class StageTextInitOptions(Object):
    @property
    def multiline(self):
        return self._multiline

    @multiline.setter
    def multiline(self, value):
        self._multiline = Boolean(value)

    def __init__(self, multiline: Boolean = false):
        self.multiline = multiline


class StaticText(DisplayObject):
    ...


class StyleSheet(EventDispatcher):
    ...


class TextColorType(Object):
    DARK_COLOR = String('darkColor')
    LIGHT_COLOR = String('lightColor')


class TextDisplayMode(Object):
    CRT = String('crt')
    DEFAULT = String('default')
    LCD = String('lcd')


class TextField(InteractiveObject):
    ...


class TextFieldAutoSize(Object):
    CENTER = String('center')
    LEFT = String('left')
    NONE = String('none')
    RIGHT = String('right')


class TextFieldType(Object):
    DYNAMIC = String('dynamic')
    INPUT = String('input')


class TextFormat(Object):
    # TODO: Properties
    @property
    def align(self):
        raise NotImplementedError

    @align.setter
    def align(self, value: String):
        raise NotImplementedError

    @property
    def blockIndent(self):
        raise NotImplementedError

    @blockIndent.setter
    def blockIndent(self, value: Object):
        raise NotImplementedError

    @property
    def bold(self):
        raise NotImplementedError

    @bold.setter
    def bold(self, value: Object):
        raise NotImplementedError

    @property
    def bullet(self):
        raise NotImplementedError

    @bullet.setter
    def bullet(self, value: Object):
        raise NotImplementedError

    @property
    def color(self):
        raise NotImplementedError

    @color.setter
    def color(self, value: Object):
        raise NotImplementedError

    @property
    def font(self) -> String:
        return self._font

    @font.setter
    def font(self, value: String):
        self._font = String(value)[:64]

    @property
    def indent(self):
        raise NotImplementedError

    @indent.setter
    def indent(self, value: Object):
        raise NotImplementedError

    @property
    def italic(self):
        raise NotImplementedError

    @italic.setter
    def italic(self, value: Object):
        raise NotImplementedError

    @property
    def kerning(self):
        raise NotImplementedError

    @kerning.setter
    def kerning(self, value: Object):
        raise NotImplementedError

    @property
    def leading(self):
        raise NotImplementedError

    @leading.setter
    def leading(self, value: Object):
        raise NotImplementedError

    @property
    def leftMargin(self):
        raise NotImplementedError

    @leftMargin.setter
    def leftMargin(self, value: Object):
        raise NotImplementedError

    @property
    def size(self):
        raise NotImplementedError

    @size.setter
    def size(self, value: Object):
        raise NotImplementedError

    @property
    def tabStops(self):
        raise NotImplementedError

    @tabStops.setter
    def tabStops(self, value: Array):
        raise NotImplementedError

    @property
    def target(self):
        raise NotImplementedError

    @target.setter
    def target(self, value: String):
        raise NotImplementedError

    @property
    def underline(self):
        raise NotImplementedError

    @underline.setter
    def underline(self, value: underline):
        raise NotImplementedError

    @property
    def url(self):
        raise NotImplementedError

    @url.setter
    def url(self, value: String):
        raise NotImplementedError

    def __init__(self, font: String = null, size: Object = null,
                 color: Object = null, bold: Object = null,
                 italic: Object = null, underline: Object = null,
                 url: String = null, target: String = null,
                 align: String = null, leftMargin: Object = null,
                 rightMargin: Object = null, indent: Object = null,
                 leading: Object = null):
        # NOTE: Defaults if null is provided (not sure if this is set here or at the spots which it used):
        #    align = "left"
        #    blockIndent = 0
        #    bold = false
        #    bullet = false
        #    color = 0x000000
        #    font = "Times New Roman" (default font is Times on Mac OS X)
        #    indent = 0
        #    italic = false
        #    kerning = false
        #    leading = 0
        #    leftMargin = 0
        #    letterSpacing = 0
        #    rightMargin = 0
        #    size = 12
        #    tabStops = [] (empty array)
        #    target = "" (empty string)
        #    underline = false
        #    url = "" (empty string)
        self.font = font
        ...


class TextFormatAlign(Object):
    CENTER = String('center')
    END = String('end')
    JUSTIFY = String('justify')
    LEFT = String('left')
    RIGHT = String('right')
    START = String('start')


class TextInteractionMode(Object):
    NORMAL = String('normal')
    SELECTION = String('selection')


class TextLineMetrics(Object):
    ...


class TextRenderer(Object):
    ...


class TextSnapshot(Object):
    ...
