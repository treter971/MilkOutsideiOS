## MilkOutsideiOS: pause button and pause menu for the iOS port.
##
## This file is written for this repository; it contains nothing from the
## game. Milk Launcher copies it into the imported game folder, as
## game/milkios/milkios_menu.rpy, every time the app starts. For a manual
## build, copy the whole ios/overlay folder into the game folder and name it
## "milkios".
##
## The icons are placeholders. Replace the files in milkios/icons/ (same names,
## any square size, PNG) to use your own:
##   pause.png   the button shown during the game
##   resume.png  save.png  load.png  preferences.png  main_menu.png
##
## Everything here is prefixed with milkios_ so it never clashes with the game.

init 999 python:

    import os

    # Where the pause button sits: (0.0, 0.0) is the top left corner,
    # (1.0, 0.0) the top right corner.
    milkios_button_align = (1.0, 0.0)

    # The button's size, as a fraction of the screen height.
    milkios_button_size = 0.10

    milkios_icon_dir = "milkios/icons/"

    def milkios_px(fraction):
        """
        A size in pixels that matches the same share of the screen, whatever
        resolution the game uses.
        """

        return max(1, int(config.screen_height * fraction))

    def milkios_icon(name, fraction):
        """
        The icon milkios/icons/<name>.png, scaled to `fraction` of the screen
        height. Falls back to a plain square if the file is missing.
        """

        fn = milkios_icon_dir + name + ".png"
        size = milkios_px(fraction)

        if renpy.loadable(fn):
            return im.Scale(fn, size, size)

        return Solid("#ffffff40", xsize=size, ysize=size)

    def milkios_layout():
        return os.environ.get("MILK_IOS_LAYOUT", "original")

    def milkios_set_layout(value):
        """
        Saves the text layout for the next launch. Ren'Py chooses the layout
        when the app starts, before the game runs, so this needs a restart.
        """

        path = os.path.join(os.path.expanduser("~"), "Documents", "milkios-layout.txt")

        try:
            with open(path, "w") as f:
                f.write(value + "\n")
            store.milkios_pending_layout = value
        except Exception as e:
            renpy.notify("Could not save the setting: %s" % e)

        renpy.restart_interaction()

    class MilkiosSetLayout(Action):
        """
        Saves the text layout. A class of our own instead of Ren'Py's
        Function action: the game defines its own `type` in the store, and
        Function's equality test calls `type`, which then recurses forever.
        Nothing in this file may call `type`.
        """

        def __init__(self, value):
            self.value = value

        def __call__(self):
            milkios_set_layout(self.value)

        def get_selected(self):
            return (store.milkios_pending_layout or milkios_layout()) == self.value

        def __eq__(self, other):
            return (self.__class__ is other.__class__) and (self.value == other.value)

        def __ne__(self, other):
            return not self.__eq__(other)

        def __hash__(self):
            return hash(("milkios_layout", self.value))

    def milkios_font_size():
        return getattr(_preferences, "font_size", 1.0)

    def milkios_button_visible():
        if main_menu or _menu:
            return False

        if renpy.get_screen("milkios_pause_menu"):
            return False

        return renpy.has_screen("save") and renpy.has_screen("load")

    # Show the pause button over the game.
    if "milkios_pause_button" not in config.overlay_screens:
        config.overlay_screens.append("milkios_pause_button")


default milkios_pending_layout = None


screen milkios_pause_button():

    zorder 150

    if milkios_button_visible():

        button:
            align milkios_button_align
            padding (milkios_px(0.02), milkios_px(0.02))
            background None
            add milkios_icon("pause", milkios_button_size)
            action ShowMenu("milkios_pause_menu")


screen milkios_pause_menu_item(icon, label, action):

    button:
        action action
        xminimum milkios_px(0.55)
        padding (milkios_px(0.02), milkios_px(0.012))
        background "#ffffff10"
        hover_background "#ffffff30"

        hbox:
            spacing milkios_px(0.03)
            add milkios_icon(icon, 0.08) yalign 0.5
            text label yalign 0.5 size milkios_px(0.05) color "#f2f2f2" font "DejaVuSans.ttf"


screen milkios_pause_menu():

    tag menu
    modal True
    zorder 200

    add Solid("#000000c8")

    $ small = milkios_px(0.035)
    $ fs = milkios_font_size()

    vbox:
        align (0.5, 0.5)
        spacing milkios_px(0.015)

        use milkios_pause_menu_item("resume", "Resume", Return())
        use milkios_pause_menu_item("save", "Save", ShowMenu("save"))
        use milkios_pause_menu_item("load", "Load", ShowMenu("load"))
        if renpy.has_screen("preferences"):
            use milkios_pause_menu_item("preferences", "Preferences", ShowMenu("preferences"))
        use milkios_pause_menu_item("main_menu", "Main menu", MainMenu())

        null height milkios_px(0.02)

        # Text size: Ren'Py's own accessibility scaling, kept in the saves'
        # preferences. Useful if some text still does not fit.
        hbox:
            spacing milkios_px(0.03)
            text "Text size: %d%%" % int(round(fs * 100)) size small color "#f2f2f2" font "DejaVuSans.ttf" yalign 0.5
            textbutton "-" action Preference("font size", max(0.5, round(fs - 0.1, 1))) text_size small text_font "DejaVuSans.ttf" text_color "#9ecbff" text_hover_color "#ffffff"
            textbutton "+" action Preference("font size", min(1.5, round(fs + 0.1, 1))) text_size small text_font "DejaVuSans.ttf" text_color "#9ecbff" text_hover_color "#ffffff"
            textbutton "Reset" action Preference("font size", 1.0) text_size small text_font "DejaVuSans.ttf" text_color "#9ecbff" text_hover_color "#ffffff"

        # Layout: "Original" is the one the game was made for (as on the Mac);
        # "Phone" is Ren'Py's phone layout, with bigger text.
        hbox:
            spacing milkios_px(0.03)
            text "Layout:" size small color "#f2f2f2" font "DejaVuSans.ttf" yalign 0.5
            textbutton "Original" action MilkiosSetLayout("original") text_size small text_font "DejaVuSans.ttf" text_color "#9ecbff" text_selected_color "#ffffff" text_selected_underline True
            textbutton "Phone" action MilkiosSetLayout("phone") text_size small text_font "DejaVuSans.ttf" text_color "#9ecbff" text_selected_color "#ffffff" text_selected_underline True

        if milkios_pending_layout and milkios_pending_layout != milkios_layout():
            text "Close the app completely and open it again to apply the layout." size small color "#ffcf70" font "DejaVuSans.ttf"
