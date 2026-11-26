# --- MilkOutsideiOS: begin ---------------------------------------------------
# Inserted into the Xcode project's base/main.py by tools/patch-xcode-project.sh.
#
# On iOS, if the app's Documents folder contains a "game" folder, Ren'Py runs
# that game instead of the one built into the app. The built-in game is the
# MilkLauncher help screen, which explains how to import the game files.
#
# This code must stay compatible with Python 2.7 (Ren'Py 7).

MILK_GAME_EXTENSIONS = (".rpa", ".rpyc", ".rpy")


def milk_on_ios():
    return os.environ.get("RENPY_PLATFORM", "").startswith("ios")


def milk_documents_dir():
    # On iOS, HOME is the app's sandbox, so this is the folder that the Files
    # app and the Finder show for this app.
    return os.path.join(os.path.expanduser("~"), "Documents")


def milk_looks_like_game(path):
    """
    True if `path` is a folder that holds Ren'Py scripts or archives.
    """

    if not os.path.isdir(path):
        return False

    for _root, _dirs, files in os.walk(path):
        for fn in files:
            if fn.lower().endswith(MILK_GAME_EXTENSIONS):
                return True

    return False


milk_using_imported_game = False
milk_original_path_to_gamedir = path_to_gamedir
milk_original_path_to_saves = path_to_saves


def path_to_gamedir(basedir, name):
    global milk_using_imported_game

    if milk_on_ios():
        imported = os.path.join(milk_documents_dir(), "game")

        if milk_looks_like_game(imported):
            milk_using_imported_game = True
            print("MilkOutsideiOS: running the imported game in", imported)

            # Ren'Py writes log.txt and traceback.txt next to the app's
            # files, which are read-only on iOS, so they would be lost.
            # Write them to Documents instead, where the Files app and the
            # Finder can show them.
            documents = milk_documents_dir()
            os.environ["RENPY_LOG_BASE"] = documents
            os.chdir(documents)

            # On iOS, Ren'Py sends its whole log to standard output, which
            # only Xcode can see. Send standard output and error to
            # Documents/log.txt instead.
            try:
                fd = os.open(os.path.join(documents, "log.txt"), os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
                os.dup2(fd, 1)
                os.dup2(fd, 2)
                os.close(fd)
                print("MilkOutsideiOS: logging to", os.path.join(documents, "log.txt"))
                sys.stdout.flush()
            except Exception as e:
                print("MilkOutsideiOS: could not open log.txt:", e)

            return imported

        print("MilkOutsideiOS: no imported game, showing the import screen.")

    return milk_original_path_to_gamedir(basedir, name)


def path_to_saves(gamedir, save_directory=None):

    # The import screen keeps its own data out of Documents, so that it never
    # mixes with the saves of the real game.
    if milk_on_ios() and not milk_using_imported_game:
        rv = os.path.join(os.path.expanduser("~"), "Library", "Caches", "MilkLauncher")

        if save_directory:
            rv = os.path.join(rv, save_directory)

        try:
            os.makedirs(rv)
        except OSError:
            pass

        return rv

    return milk_original_path_to_saves(gamedir, save_directory)

# --- MilkOutsideiOS: end -----------------------------------------------------
