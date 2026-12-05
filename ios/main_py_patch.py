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


# Name of the folder, inside the imported game folder, that receives this
# repository's overlay (ios/overlay): the pause button and menu.
MILK_OVERLAY_DIR = "milkios"

# The placeholder icons shipped by v1.2 to v1.4. When the game folder still
# holds one of these, the app replaces it with the current icon.
MILK_OLD_PLACEHOLDER_SHA1 = (
    "1e2aecb2c2129469fbd35e00f303cc5d43c9f7a0",  # load.png
    "1fa75666acbba20ad0c9638a0135a19d564c1250",  # main_menu.png
    "cbd9963df7496c55000e272c793906f365db1bed",  # pause.png
    "70eae265852c48bf42df41abafc87c364e4fa195",  # preferences.png
    "aa874fc8bdf1a06f488dc8e7ca025e0756498eb4",  # resume.png
    "7cfb505b5d640c474801b88cbd2c364569c963f7",  # save.png
)

# File in Documents that remembers the text layout chosen in the pause menu.
MILK_LAYOUT_FILE = "milkios-layout.txt"


def milk_read_layout():
    """
    Returns "original" (the PC layout the game was made for, the default) or
    "phone" (Ren'Py's phone layout, which enlarges the text).
    """

    try:
        with open(os.path.join(milk_documents_dir(), MILK_LAYOUT_FILE)) as f:
            value = f.read().strip().lower()
    except Exception:
        value = ""

    if value == "phone":
        return "phone"

    return "original"


def milk_choose_variants():
    """
    On an iPhone, Ren'Py picks the "small" and "phone" screen variants. Games
    built from Ren'Py's template then switch to bigger text and a different
    text box, which is why the dialogue spills out of the game's own text
    box. Unless the player picked the phone layout, report the variants of a
    large screen instead, as on the Mac, and keep "touch" for touch input.
    """

    if "RENPY_VARIANT" in os.environ:
        return

    layout = milk_read_layout()
    os.environ["MILK_IOS_LAYOUT"] = layout

    if layout == "original":
        os.environ["RENPY_VARIANT"] = "touch mobile ios large"
        print("MilkOutsideiOS: using the original (large screen) layout.")
    else:
        print("MilkOutsideiOS: using Ren'Py's phone layout.")


def milk_install_overlay(basedir, gamedir):
    """
    Copies ios/overlay (shipped in the app, next to main.py) into
    <gamedir>/milkios. Scripts are replaced when they change, so an app update
    brings the new version. Other files (the icons) are copied when missing,
    or when the file there is one an earlier version of the app installed and
    the player never changed, so new icons arrive with an update while icons
    the player replaced in the Files app are kept.
    """

    import hashlib
    import shutil

    def sha1(path):
        with open(path, "rb") as f:
            return hashlib.sha1(f.read()).hexdigest()

    candidates = [os.path.join(basedir, "milk_ios_overlay")]

    try:
        candidates.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), "milk_ios_overlay"))
    except NameError:
        pass

    src = None

    for c in candidates:
        if os.path.isdir(c):
            src = c
            break

    if src is None:
        print("MilkOutsideiOS: no overlay in the app, skipping the pause menu.")
        return

    dst_root = os.path.join(gamedir, MILK_OVERLAY_DIR)

    # Hashes of files the app installed before: the placeholder icons of
    # v1.2 to v1.4, plus whatever later versions recorded in the manifest.
    manifest = os.path.join(dst_root, ".milkios-installed")
    replaceable = set(MILK_OLD_PLACEHOLDER_SHA1)

    try:
        with open(manifest) as f:
            replaceable.update(line.strip() for line in f if line.strip())
    except (IOError, OSError):
        pass

    installed = set()

    for root, _dirs, files in os.walk(src):
        rel = os.path.relpath(root, src)
        dst_dir = os.path.normpath(os.path.join(dst_root, rel))

        if not os.path.isdir(dst_dir):
            os.makedirs(dst_dir)

        for fn in files:
            s = os.path.join(root, fn)
            d = os.path.join(dst_dir, fn)

            if fn.lower().endswith(".rpy") and os.path.exists(d):
                with open(s, "rb") as a:
                    new = a.read()
                with open(d, "rb") as b:
                    old = b.read()
                if new == old:
                    continue
            elif os.path.exists(d):
                old = sha1(d)
                if old == sha1(s):
                    installed.add(old)
                    continue
                if old not in replaceable:
                    continue

            shutil.copyfile(s, d)
            print("MilkOutsideiOS: installed", d)

            if not fn.lower().endswith(".rpy"):
                installed.add(sha1(d))

    try:
        with open(manifest, "w") as f:
            f.write("\n".join(sorted(replaceable | installed)) + "\n")
    except (IOError, OSError) as e:
        print("MilkOutsideiOS: could not write", manifest, e)


milk_using_imported_game = False
milk_original_path_to_gamedir = path_to_gamedir
milk_original_path_to_saves = path_to_saves


def path_to_gamedir(basedir, name):
    global milk_using_imported_game

    if milk_on_ios():
        try:
            milk_choose_variants()
        except Exception as e:
            print("MilkOutsideiOS: could not choose the layout:", e)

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

            try:
                milk_install_overlay(basedir, imported)
            except Exception as e:
                print("MilkOutsideiOS: could not install the pause menu:", e)

            return imported

        print("MilkOutsideiOS: no imported game, showing the import screen.")

    return milk_original_path_to_gamedir(basedir, name)


def milk_disable_hw_video():
    """
    Games made with Ren'Py 7.3.5 or older get config.hw_video = True from
    Ren'Py's compatibility code. On iOS, that plays movies with Apple's
    AVPlayer, which cannot read WebM or Ogg videos, nor videos inside .rpa
    archives: the screen stays black. Ren'Py's own decoder plays them, so
    force config.hw_video = False whenever an audio channel is registered,
    which covers the "movie" channel created late in init.
    """

    import renpy.audio.audio
    import renpy.audio.music

    original = renpy.audio.audio.register_channel

    if getattr(original, "milk_patched", False):
        return

    def register_channel(*args, **kwargs):
        if renpy.config.hw_video:
            print("MilkOutsideiOS: turning off config.hw_video so movies play.")
            renpy.config.hw_video = False

        return original(*args, **kwargs)

    register_channel.milk_patched = True

    renpy.audio.audio.register_channel = register_channel
    renpy.audio.music.register_channel = register_channel


def path_to_saves(gamedir, save_directory=None):

    # Called by Ren'Py after it is imported and before the game's init code
    # runs, which is the right time to adjust the engine.
    if milk_on_ios() and milk_using_imported_game:
        try:
            milk_disable_hw_video()
        except Exception as e:
            print("MilkOutsideiOS: could not patch movie playback:", e)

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
