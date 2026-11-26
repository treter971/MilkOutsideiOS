## MilkLauncher: the screen shown while no game has been imported.
##
## It explains where to copy the "game" folder, and checks the app's Documents
## folder for the most common mistakes.

init python:

    import os

    MILK_GAME_EXTENSIONS = (".rpa", ".rpyc", ".rpy")

    def milk_documents_dir():
        return os.path.join(os.path.expanduser("~"), "Documents")

    def milk_has_game_files(path, recursive=True):
        if not os.path.isdir(path):
            return False

        if not recursive:
            return any(fn.lower().endswith(MILK_GAME_EXTENSIONS) for fn in os.listdir(path))

        for _root, _dirs, files in os.walk(path):
            for fn in files:
                if fn.lower().endswith(MILK_GAME_EXTENSIONS):
                    return True

        return False

    def milk_diagnose():
        """
        Returns (ready, english, french): whether a game is ready to run, and
        a short explanation in both languages.
        """

        docs = milk_documents_dir()
        game = os.path.join(docs, "game")

        if milk_has_game_files(game):
            return (True,
                "The game folder is in place. Close the app completely (swipe it away in the app switcher), then open it again.",
                "Le dossier game est en place. Fermez complètement l'app (balayez-la vers le haut dans le sélecteur d'apps), puis rouvrez-la.")

        if os.path.isdir(game):
            return (False,
                "A \"game\" folder exists, but it holds no game files (.rpa or .rpyc). The copy may be empty or still in progress.",
                "Un dossier \"game\" existe, mais il ne contient aucun fichier du jeu (.rpa ou .rpyc). La copie est peut-être vide ou pas terminée.")

        for nested in ("autorun/game", "Resources/autorun/game", "Contents/Resources/autorun/game"):
            if milk_has_game_files(os.path.join(docs, nested)):
                return (False,
                    "The game folder is inside \"%s\". Move the \"game\" folder itself directly into the app's folder." % nested.rsplit("/", 1)[0],
                    "Le dossier game est dans \"%s\". Déplacez le dossier \"game\" lui-même directement dans le dossier de l'app." % nested.rsplit("/", 1)[0])

        if milk_has_game_files(docs, recursive=False):
            return (False,
                "Game files were copied loose. Put them inside a folder named \"game\" (the whole folder, not just its contents).",
                "Les fichiers du jeu ont été copiés en vrac. Mettez-les dans un dossier nommé \"game\" (le dossier entier, pas seulement son contenu).")

        return (False,
            "No game found yet.",
            "Aucun jeu trouvé pour l'instant.")

    def milk_refresh():
        store.milk_status = milk_diagnose()
        renpy.restart_interaction()

default milk_status = (False, "", "")

style milk_text is default:
    color "#f2f2f2"
    size 22

style milk_title is milk_text:
    size 34
    bold True

style milk_button_text is milk_text:
    color "#9ecbff"
    hover_color "#ffffff"
    size 26

screen import_help():

    add Solid("#15151f")

    viewport:
        mousewheel True
        draggable True
        scrollbars None
        xpos 60
        ypos 40
        xsize 1160
        ysize 640

        vbox:
            spacing 14
            xmaximum 1160

            text "Milk Launcher" style "milk_title"

            text "To play, copy the game's {b}game{/b} folder from your own Steam copy into this app:" style "milk_text"
            text "1. On your Mac, in Steam: right-click the game > Manage > Browse local files. Right-click the .app > Show Package Contents > Contents/Resources/autorun." style "milk_text"
            text "2. Connect this device to the Mac. In the Finder, select it > Files tab, then drag the {b}game{/b} folder onto MilkLauncher. (Or use the Files app: On My iPhone > MilkLauncher.)" style "milk_text"
            text "3. Close this app completely and open it again." style "milk_text"

            null height 8

            text "Pour jouer, copiez le dossier {b}game{/b} de votre copie Steam dans cette app :" style "milk_text"
            text "1. Sur le Mac, dans Steam : clic droit sur le jeu > Gérer > Parcourir les fichiers locaux. Clic droit sur le .app > Afficher le contenu du paquet > Contents/Resources/autorun." style "milk_text"
            text "2. Branchez l'appareil au Mac. Dans le Finder, sélectionnez-le > onglet Fichiers, puis glissez le dossier {b}game{/b} sur MilkLauncher. (Ou l'app Fichiers : Sur mon iPhone > MilkLauncher.)" style "milk_text"
            text "3. Fermez complètement cette app et rouvrez-la." style "milk_text"

            null height 8

            $ ready, english, french = milk_status

            text ("{color=#8fe28f}" if ready else "{color=#ffcf70}") + english + "{/color}" style "milk_text"
            text ("{color=#8fe28f}" if ready else "{color=#ffcf70}") + french + "{/color}" style "milk_text"

            hbox:
                spacing 50
                textbutton "Check again / Vérifier" action Function(milk_refresh) text_style "milk_button_text"
                textbutton "Quit / Quitter" action Quit(confirm=False) text_style "milk_button_text"

label main_menu:
    return

label start:
    $ milk_refresh()
    call screen import_help
    return
