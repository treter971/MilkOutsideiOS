## MilkOutsideiOS: pause button and pause menu for the iOS port.
##
## This file is written for this repository; it contains nothing from the
## game. Milk Launcher copies it into the imported game folder, as
## game/milkios/milkios_menu.rpy, every time the app starts. For a manual
## build, copy the whole ios/overlay folder into the game folder and name it
## "milkios".
##
## The icons are 32x32 pixel art, stored at 256x256 (scaled up 8 times with
## nearest neighbour so they stay sharp). Replace the files in milkios/icons/
## (same names, any square size, PNG) to use your own:
##   pause.png   the button shown during the game
##   resume.png  save.png  load.png  preferences.png  main_menu.png
##
## The game's own save, load and preferences screens are not usable (they show
## an empty page with only a title), so this file has its own, in English.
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
        return getattr(_preferences, "font_size", 1.0) or 1.0

    def milkios_tpx(fraction):
        """
        A text size that stays the same whatever the Text size setting is:
        Ren'Py multiplies every text size by that setting, so divide it out.
        """

        return max(1, int(config.screen_height * fraction / milkios_font_size()))

    def milkios_thumbnail(slot, width_fraction):
        """
        The save's screenshot, scaled to `width_fraction` of the screen height.
        """

        width = milkios_px(width_fraction)
        tw = max(1, config.thumbnail_width)
        th = max(1, config.thumbnail_height)
        zoom = float(width) / tw
        height = int(th * zoom)

        if not FileLoadable(slot):
            return Solid("#ffffff10", xsize=width, ysize=height)

        return Transform(FileScreenshot(slot), zoom=zoom)

    def milkios_button_visible():
        if main_menu or _menu:
            return False

        if renpy.get_screen("milkios_pause_menu"):
            return False

        return True

    # Show the pause button over the game.
    if "milkios_pause_button" not in config.overlay_screens:
        config.overlay_screens.append("milkios_pause_button")

    milkios_slots_per_page = 6
    milkios_pages = 5

    # Colors and font of the menus.
    milkios_fg = "#f2f2f2"
    milkios_link = "#9ecbff"
    milkios_font = "DejaVuSans.ttf"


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


## A big button with fixed-size text, easy to tap.
screen milkios_text_button(label, action, width=0.22, height=0.11, size=0.05):

    button:
        action action
        xysize (milkios_px(width), milkios_px(height))
        background "#ffffff18"
        hover_background "#ffffff40"
        selected_background "#9ecbff50"
        insensitive_background "#ffffff08"

        text label align (0.5, 0.5) size milkios_tpx(size) font milkios_font color milkios_fg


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
            text label yalign 0.5 size milkios_tpx(0.05) color milkios_fg font milkios_font


screen milkios_pause_menu():

    tag menu
    modal True
    zorder 200

    add Solid("#000000c8")

    $ fs = milkios_font_size()

    hbox:
        align (0.5, 0.5)
        spacing milkios_px(0.08)

        vbox:
            yalign 0.5
            spacing milkios_px(0.015)

            use milkios_pause_menu_item("resume", "Resume", Return())
            use milkios_pause_menu_item("save", "Save", ShowMenu("milkios_save"))
            use milkios_pause_menu_item("load", "Load", ShowMenu("milkios_load"))
            use milkios_pause_menu_item("preferences", "Preferences", ShowMenu("milkios_preferences"))
            use milkios_pause_menu_item("main_menu", "Main menu", MainMenu())

        vbox:
            yalign 0.5
            spacing milkios_px(0.02)

            # Text size: Ren'Py's own accessibility scaling. These buttons
            # keep the same size whatever the setting is.
            text "Text size: %d%%" % int(round(fs * 100)) size milkios_tpx(0.045) color milkios_fg font milkios_font

            hbox:
                spacing milkios_px(0.025)
                use milkios_text_button("−", Preference("font size", max(0.5, round(fs - 0.1, 1))), width=0.14, height=0.14, size=0.08)
                use milkios_text_button("+", Preference("font size", min(1.5, round(fs + 0.1, 1))), width=0.14, height=0.14, size=0.08)
                use milkios_text_button("Reset", Preference("font size", 1.0), width=0.2, height=0.14, size=0.045)

            null height milkios_px(0.02)

            # Layout: "Original" is the one the game was made for (as on the
            # Mac); "Phone" is Ren'Py's phone layout, with bigger text.
            text "Layout" size milkios_tpx(0.045) color milkios_fg font milkios_font

            hbox:
                spacing milkios_px(0.025)
                use milkios_text_button("Original", MilkiosSetLayout("original"), width=0.25, height=0.11, size=0.045)
                use milkios_text_button("Phone", MilkiosSetLayout("phone"), width=0.25, height=0.11, size=0.045)

            if milkios_pending_layout and milkios_pending_layout != milkios_layout():
                text "Close the app completely and\nopen it again to apply the layout." size milkios_tpx(0.032) color "#ffcf70" font milkios_font


## Save and load. Both use the same slot grid.

screen milkios_save():
    tag menu
    use milkios_file_slots("Save", True)


screen milkios_load():
    tag menu
    use milkios_file_slots("Load", False)


screen milkios_file_slots(title, saving):

    modal True
    zorder 200

    add Solid("#000000e6")


    vbox:
        align (0.5, 0.5)
        spacing milkios_px(0.025)

        hbox:
            spacing milkios_px(0.04)
            use milkios_text_button("Back", ShowMenu("milkios_pause_menu"), width=0.22, height=0.1, size=0.045)
            text title size milkios_tpx(0.07) color milkios_fg font milkios_font yalign 0.5

        grid 3 2:
            spacing milkios_px(0.02)

            for i in range(1, milkios_slots_per_page + 1):

                $ slot = i
                $ loadable = FileLoadable(slot)

                button:
                    if saving:
                        action If(loadable, Show("milkios_confirm", message="Overwrite this save?", yes=FileSave(slot, confirm=False)), FileSave(slot, confirm=False))
                    else:
                        action If(loadable, Show("milkios_confirm", message="Load this save? Unsaved progress will be lost.", yes=FileLoad(slot, confirm=False)), None)

                    background "#ffffff14"
                    hover_background "#ffffff38"
                    padding (milkios_px(0.012), milkios_px(0.012))

                    vbox:
                        spacing milkios_px(0.008)
                        add milkios_thumbnail(slot, 0.38)
                        text FileTime(slot, format="%Y-%m-%d %H:%M", empty="Empty slot") size milkios_tpx(0.032) color milkios_fg font milkios_font

        hbox:
            xalign 0.5
            spacing milkios_px(0.02)

            for p in range(1, milkios_pages + 1):
                use milkios_text_button(str(p), FilePage(p), width=0.1, height=0.09, size=0.045)


screen milkios_confirm(message, yes):

    modal True
    zorder 300

    add Solid("#000000b0")

    frame:
        align (0.5, 0.5)
        background "#1d1d28"
        padding (milkios_px(0.05), milkios_px(0.04))

        vbox:
            spacing milkios_px(0.04)

            text message size milkios_tpx(0.045) color milkios_fg font milkios_font xalign 0.5

            hbox:
                xalign 0.5
                spacing milkios_px(0.04)
                use milkios_text_button("Yes", [Hide("milkios_confirm"), yes], width=0.22, height=0.11, size=0.045)
                use milkios_text_button("No", Hide("milkios_confirm"), width=0.22, height=0.11, size=0.045)


## Preferences: the essentials, in English.

screen milkios_slider(label, value):

    hbox:
        spacing milkios_px(0.03)
        text label size milkios_tpx(0.042) color milkios_fg font milkios_font yalign 0.5 min_width milkios_px(0.45)
        bar:
            value value
            xsize milkios_px(0.8)
            ysize milkios_px(0.07)
            yalign 0.5
            left_bar Solid(milkios_link)
            right_bar Solid("#ffffff30")
            thumb None
            left_gutter 0
            right_gutter 0
            thumb_offset 0


screen milkios_preferences():

    tag menu
    modal True
    zorder 200

    add Solid("#000000e6")

    vbox:
        align (0.5, 0.5)
        spacing milkios_px(0.035)

        hbox:
            spacing milkios_px(0.04)
            use milkios_text_button("Back", ShowMenu("milkios_pause_menu"), width=0.22, height=0.1, size=0.045)
            text "Preferences" size milkios_tpx(0.07) color milkios_fg font milkios_font yalign 0.5

        use milkios_slider("Text speed", Preference("text speed"))
        use milkios_slider("Auto-forward", Preference("auto-forward time"))
        use milkios_slider("Music volume", Preference("music volume"))
        use milkios_slider("Sound volume", Preference("sound volume"))

        hbox:
            spacing milkios_px(0.03)
            text "Skip" size milkios_tpx(0.042) color milkios_fg font milkios_font yalign 0.5 min_width milkios_px(0.45)
            use milkios_text_button("Seen text", Preference("skip", "seen"), width=0.3, height=0.1, size=0.04)
            use milkios_text_button("All text", Preference("skip", "all"), width=0.3, height=0.1, size=0.04)
