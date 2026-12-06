# MilkOutsideiOS

A guide to playing **Milk outside a bag of milk outside a bag of milk** on iPhone or iPad, using **your own Steam copy** of the game.

> [!IMPORTANT]
> This repository contains **no game files** and never will. You must have bought the game on Steam. This guide explains how to build the iOS app yourself, on your own Mac, from your own files.

---

## Contents

1. [Legal disclaimer](#legal-disclaimer)
2. [Two ways to install](#two-ways-to-install)
3. [Milk Launcher: import the game into the app](#milk-launcher-import-the-game-into-the-app)
4. [Requirements](#requirements)
5. [Step 1: Install Ren'Py 7.5.3](#step-1-install-renpy-753)
6. [Step 2: Install iOS support](#step-2-install-ios-support)
7. [Step 3: Copy the `game` folder](#step-3-copy-the-game-folder)
8. [Step 4: Create the Xcode project](#step-4-create-the-xcode-project)
9. [Step 5: Sign the app in Xcode](#step-5-sign-the-app-in-xcode)
10. [Step 6: Prepare your iPhone](#step-6-prepare-your-iphone)
11. [Step 7: Install and launch the game](#step-7-install-and-launch-the-game)
12. [Pause menu and text layout](#pause-menu-and-text-layout)
13. [Troubleshooting](#troubleshooting)
14. [Milk inside a bag of milk](#milk-inside-a-bag-of-milk)
15. [Contributing](#contributing)

---

## Legal disclaimer

- This project is **unofficial**. It is not affiliated with, endorsed by, or supported by Nikita Kryukov or by the games' publishers or distributors.
- **You must own the game** (bought on Steam or elsewhere) to follow this guide.
- **No game files are distributed here**: no scripts (`.rpy`, `.rpyc`), no archives (`.rpa`), no images, no audio, and no generated Xcode project (it contains the game).
- The app you build is **for your personal use only**. Do not share it, upload it, or publish it on the App Store.
- If you enjoy the game, support its author by buying it.

This guide is provided as is, without any warranty. Use it at your own risk.

---

## Two ways to install

| | **Milk Launcher** (recommended) | **Manual build** |
|---|---|---|
| What you build | An app with Ren'Py and an import screen, **no game files** | An app with the game built in |
| Where the game comes from | You copy the `game` folder into the app after installing it | Copied into the Xcode project before building |
| Needs Xcode | No if you use the IPA built by GitHub Actions; yes to build it yourself | Yes |
| Guide | [Milk Launcher](#milk-launcher-import-the-game-into-the-app) | [Steps 1 to 7](#requirements) |

---

## Milk Launcher: import the game into the app

Milk Launcher is a small app, made from this repository, that runs a game you copy into it. It contains Ren'Py 7.5.3 and a help screen, and nothing from the game. When it starts, it looks for a `game` folder in its own Documents folder: if there is one, it runs that game; otherwise it shows how to import it.

> [!NOTE]
> There is no Steam login in the app. You copy the files from your own Steam installation. A Steam login would need a Steam client written for iOS, which does not exist today.

The app icon is fan art by [this SteamGridDB artist](https://www.steamgriddb.com/profile/76561198273374853), used with credit. It is not taken from the game files.

### A. Get the IPA

**Option 1: download it from the [latest release](../../releases/latest).** Download `MilkLauncher.ipa`. It is rebuilt automatically each time `main` changes. (Builds of other branches are on the [Build IPA workflow](../../actions/workflows/build-ipa.yml) page, as the **MilkLauncher-ipa** artifact.) The IPA is **unsigned**: the next step signs it with your Apple ID.

**Option 2: build it yourself on your Mac** (Xcode 13 on Big Sur works):

1. Do [Steps 1 and 2](#step-1-install-renpy-753) (Ren'Py 7.5.3 and iOS support).
2. Copy the `MilkLauncher` folder of this repository into your Ren'Py **Projects Directory**, then click **Refresh** in the launcher.
3. Select **MilkLauncher**, then **iOS > Create Xcode Project** (see [Step 4](#step-4-create-the-xcode-project)). Say you put it in `projects/milklauncher-ios`.
4. In Terminal, from this repository's folder, run:
   ```sh
   sh tools/patch-xcode-project.sh ~/RenPy/projects/milklauncher-ios
   ```
   This makes the app load the game from its Documents folder, and makes that folder visible in Files and the Finder. **Run it again after every "Update Xcode Project".**
5. Sign and install from Xcode as in [Steps 5 to 7](#step-5-sign-the-app-in-xcode), then skip to C below.

### B. Install the IPA

Use a sideloading tool such as [Sideloadly](https://sideloadly.io/) or [AltStore](https://altstore.io/): connect the iPhone, drop `MilkLauncher.ipa` into the tool, and sign in with your Apple ID. The 7-day limit of free accounts applies, as described in [Step 7](#step-7-install-and-launch-the-game). Enable Developer Mode if iOS asks for it ([Step 6](#step-6-prepare-your-iphone)).

### C. Copy the game into the app

1. Find the `game` folder of your Steam copy, as in [Step 3](#step-3-copy-the-game-folder) (Mac version: inside the `.app`, under `Contents/Resources/autorun/game`).
2. Connect the iPhone to the Mac and open the **Finder**. Select the iPhone in the sidebar, open the **Files** tab, and drag the **`game` folder itself** onto **MilkLauncher**.
   Without a Mac: put the folder in iCloud Drive, then in the **Files** app move it to **On My iPhone > MilkLauncher**.
3. Close the app completely (swipe it away in the app switcher) and open it again. The game starts.

The app's folder should look like this:

```
MilkLauncher/
├── game/          ← the folder you copied (with the .rpa / .rpyc files)
│   └── milkios/   ← added by the app: the pause menu (see below)
├── milkios-layout.txt   (created if you change the layout)
└── (saves, created by the game)
```

If the help screen still shows, it says what is wrong (for example, the files were copied without their `game` folder). Tap **Check again** after fixing it.

> [!TIP]
> The saves live next to the `game` folder, so you can back them up from the Finder. Deleting the app deletes the game files and the saves.

---

## Requirements

| What | Details |
|---|---|
| A Mac | Tested on macOS Big Sur with Xcode 13. |
| Xcode | Free on the Mac App Store (older versions are available at [developer.apple.com](https://developer.apple.com/download/all/)). |
| An Apple ID | A free account is enough (see the limitations below). |
| An iPhone or iPad | With a USB cable to connect it to the Mac. |
| The game on Steam | The Mac version is the easiest, but the files from the Windows version work too (see Step 3). |
| About 2 GB of free space | For Ren'Py, iOS support, and the build. |

> [!TIP]
> **Avoid spaces and parentheses** in every folder path you use (for example `~/RenPy/MilkOutside`, not `~/My Games (Ren'Py)/Milk Outside`). This prevents many build errors.

---

## Step 1: Install Ren'Py 7.5.3

Download **Ren'Py 7.5.3** (the Mac SDK, a `.dmg` file) here:
**https://www.renpy.org/release/7.5.3**

> [!WARNING]
> **Do not use Ren'Py 8.x.** Recent versions (for example 8.6) generate an Xcode project that requires the `DeclaredAgeRange` framework, which only exists in very recent versions of Xcode. On Big Sur with Xcode 13, the build fails. Version 7.5.3 works.

1. Open the `.dmg` and copy the `renpy-7.5.3-sdk` folder to a location without spaces, for example `~/RenPy/renpy-7.5.3-sdk`.
2. Launch `renpy.app` from that folder.
   If macOS refuses to open it: right-click `renpy.app` > **Open**, then confirm.

---

## Step 2: Install iOS support

In the Ren'Py launcher:

1. Open **Preferences** > **Install libraries** and install **iOS Support**.
   Depending on the version, the launcher may instead offer to install it the first time you click **iOS**.
2. Wait for the download and installation to finish.

While you are in Preferences, note the **Projects Directory**: this is where the game will go. If needed, choose a folder without spaces, for example `~/RenPy/projects`.

---

## Step 3: Copy the `game` folder

You need to copy the game's `game` folder (the one containing the `.rpa` / `.rpyc` files) into a new Ren'Py project.

### From the Mac version on Steam

1. In Steam: right-click the game > **Manage** > **Browse local files**.
2. Right-click the game application (the `.app` file) > **Show Package Contents**.
3. Open `Contents/Resources/autorun/`.
4. Copy the **`game`** folder.

### From the Windows version

The `game` folder sits right next to the game's `.exe` file. Copy it to your Mac.

### Create the project

1. In the Ren'Py **Projects Directory**, create a folder named **`MilkOutside`** (no spaces).
2. Paste the `game` folder into it. You should end up with:

```
projects/
└── MilkOutside/
    └── game/
        ├── archive.rpa   (or several .rpa / .rpyc files)
        └── ...
```

3. In the Ren'Py launcher, click **Refresh**. `MilkOutside` should appear in the project list.
4. Optional: click **Launch Project** to check that the game runs on your Mac.

---

## Step 4: Create the Xcode project

1. In the project list, **select `MilkOutside`** (not `tutorial` or `the_question`, which are selected by default).
2. Click **iOS**.
3. Click **Create Xcode Project**.
4. When Ren'Py asks where to put it, choose **the Projects Directory, next to `MilkOutside`**. For example:

```
projects/
├── MilkOutside/
└── milkoutside-ios/     ← the Xcode project
```

5. If Ren'Py offers to update the Xcode project (**Update Xcode Project**), accept: this is the step that copies the game into the project.
6. Click **Launch Xcode**, or double-click the `.xcodeproj` file.

> [!NOTE]
> If the `game` folder changes later, run **iOS > Update Xcode Project** again before rebuilding.

---

## Step 5: Sign the app in Xcode

1. In Xcode, open **Xcode > Preferences (or Settings) > Accounts** and add your Apple ID if it is not there yet.
2. In the left-hand panel (the navigator), click **the blue project icon** at the very top.
3. In the column that appears, under **TARGETS**, select the app target.
4. Open the **Signing & Capabilities** tab.
5. Check **Automatically manage signing**.
6. Under **Team**, choose your **(Personal Team)**.
7. Under **Bundle Identifier**, enter a **unique** identifier, for example `com.yourname.milkoutside`. If it is rejected, change it (for example by adding some digits).

There should be no more red errors in this tab.

---

## Step 6: Prepare your iPhone

1. Connect the iPhone to the Mac with the cable, unlock it, and tap **Trust This Computer**.
2. **iOS 16 and later: enable Developer Mode.**
   Go to **Settings > Privacy & Security > Developer Mode**, turn it on, then restart the iPhone and confirm.
   (The option sometimes appears only after the iPhone has been connected to Xcode once.)
3. In Xcode, at the top of the window, choose your iPhone as the run destination (instead of a simulator).

> [!NOTE]
> **The first connection takes a long time.** Xcode shows *"Preparing device"* or *"Extracting shared cache symbols"*, and this can take **5 to 20 minutes, sometimes longer**. This is normal: let it finish without unplugging the iPhone. It only happens once (and again after an iOS update).

---

## Step 7: Install and launch the game

1. In Xcode, click the **▶ (Run)** button or press `Cmd + R`.
2. On the first launch, the iPhone refuses to open the app (*"Untrusted Developer"*). Go to:
   **Settings > General > VPN & Device Management**, tap your Apple ID under *Developer App*, then tap **Trust**.
3. Launch the app again from the Home Screen (or click ▶ in Xcode again).

The game is now installed on your iPhone.

> [!IMPORTANT]
> **With a free Apple account, the app expires after 7 days** and will no longer open. To renew it, connect the iPhone to the Mac and click ▶ in Xcode again. Your saves are kept as long as the app is not deleted.
> A free account is also limited to 3 such apps installed at the same time. A paid Apple Developer account ($99/year) removes these limits (the app then stays valid for 1 year).

---

## Pause menu and text layout

### Text that overflows the text box

On an iPhone, Ren'Py reports a "phone" screen. Games built from Ren'Py's template then switch to a phone layout with bigger text, which does not fit in the game's own text box. Milk Launcher (from v1.2) tells Ren'Py it runs on a large screen instead, so the game looks the way it does on a Mac. Nothing in the game is changed.

If you prefer Ren'Py's phone layout, choose **Layout: Phone** in the pause menu, then close the app completely and open it again. Choose **Original** to go back. The choice is saved in `milkios-layout.txt` in the app's folder.

If some text still does not fit, use **Text size −/+** in the pause menu (Ren'Py's own text scaling, from 50% to 150%). It applies immediately.

### Pause menu

During the game, a pause button sits in the top right corner. It opens a menu with **Resume**, **Save**, **Load**, **Preferences** and **Main menu**, plus the text size and layout settings above.

The game's own save, load and preferences screens show an empty page on iOS, so the pause menu has its own, in English: 6 save slots per page over 5 pages (with a confirmation before overwriting or loading), and preferences for text speed, auto-forward, music and sound volume, and skipping. Saves made there are ordinary Ren'Py saves, stored next to the `game` folder.

The menu is our own Ren'Py script, [`ios/overlay/milkios_menu.rpy`](ios/overlay/milkios_menu.rpy). Milk Launcher ships it and copies it into `game/milkios/` each time it starts. It adds a screen on top of the game and changes none of the game's files.

**Replacing the icons.** The icons are 32x32 pixel art drawn for this port, stored at 256x256 in [`ios/overlay/icons/`](ios/overlay/icons):

| File | Used for |
|---|---|
| `pause.png` | The button shown during the game |
| `resume.png` | Resume |
| `save.png` | Save |
| `load.png` | Load |
| `preferences.png` | Preferences |
| `main_menu.png` | Main menu |

Use square PNG files with the same names (any size; transparency works). Two ways to change them:

- **Without rebuilding:** replace the files in **MilkLauncher > game > milkios > icons** with the Finder or the Files app, then restart the app. The app never overwrites icons you changed. It only replaces icons that an earlier version of the app installed, so an update brings the new icons.
- **For every new install:** replace the files in `ios/overlay/icons/` in your copy of this repository before building the IPA.

To move the button or change its size, edit `milkios_button_align` and `milkios_button_size` at the top of `milkios_menu.rpy`.

### Manual build

For an app built with Steps 1 to 7, copy the `ios/overlay` folder into your project's `game` folder and rename it `milkios` (so you get `MilkOutside/game/milkios/milkios_menu.rpy`), then run **Update Xcode Project**. To also get the original text layout, run `sh tools/patch-xcode-project.sh` on your Xcode project folder, as in [Option 2](#a-get-the-ipa) above.

---

## Troubleshooting

| Problem | Solution |
|---|---|
| Build error mentioning **`DeclaredAgeRange`** | The project was generated with Ren'Py 8.x. Install **Ren'Py 7.5.3** and recreate the Xcode project with it (Steps 1 to 4). |
| The `MilkOutside` project does not appear in the launcher | Make sure it is inside the *Projects Directory* shown in Preferences and that it contains a `game` folder, then click **Refresh**. |
| The Xcode project contains the tutorial instead of the game | The `tutorial` project was selected. Select `MilkOutside`, then **iOS > Create Xcode Project** (or **Update Xcode Project**). |
| Unexpected build errors, files not found | A path probably contains a space or parentheses. Move Ren'Py, the project, and the Xcode project to folders without spaces, then recreate the Xcode project. |
| *"Signing for ... requires a development team"* | Step 5: choose your **Personal Team** under *Signing & Capabilities*. |
| *"Failed to register bundle identifier"* / identifier already taken | Choose a unique **Bundle Identifier** (`com.yourname.milkoutside2`, etc.). |
| *"Untrusted Developer"* on the iPhone | **Settings > General > VPN & Device Management** > your account > **Trust**. |
| The iPhone does not appear in Xcode, or *"Developer Mode disabled"* | Enable **Developer Mode** (Step 6), unlock the iPhone, accept *Trust This Computer*, and try another cable or USB port. |
| Xcode is stuck on *"Extracting shared cache symbols"* | This is normal on the first connection and can take 20 minutes or more. Keep the iPhone plugged in and unlocked. |
| Xcode says the iPhone's iOS version is not supported | Your version of Xcode is too old for the device's iOS version. You need a newer Xcode (and sometimes a newer macOS). Ren'Py 7.5.3 is still the right choice for generating the project. |
| The app stops opening after a few days | With a free account, the app expires after 7 days. Connect the iPhone to the Mac and click ▶ in Xcode again. |
| The dialogue spills out of the text box | Update to Milk Launcher v1.2 or later, and check that **Layout** is set to **Original** in the pause menu. If it still does not fit, lower **Text size**. |
| No pause button in the game | Restart the app once after updating. Check that `game/milkios/milkios_menu.rpy` exists in the app's folder; `log.txt` says whether the app installed it. |
| The app crashes or shows a black screen on launch | Make sure you copied **the `game` folder itself** (with the `.rpa`/`.rpyc` files inside), not just its contents or its parent folder. Then run **Update Xcode Project** and rebuild. Also test the project on the Mac (*Launch Project*). |

For any other problem, open an issue on this repository with your macOS, Xcode, and iOS versions and the exact error message. **Never attach game files.**

---

## Milk inside a bag of milk

The same method should also work for **Milk inside a bag of milk inside a bag of milk**: repeat Steps 3 to 7 with a project named, for example, `MilkInside` and a different Bundle Identifier (`com.yourname.milkinside`). This has not been tested yet; feedback is welcome.

---

## Contributing

Fixes and improvements to the guide are welcome (pull requests or issues).

One absolute rule: **no game files** in this repository (scripts, archives, images, audio, generated Xcode projects). The `.gitignore` blocks most of these files, but always check what you are adding with `git status` before every commit.

Ren'Py already handles touch input (tapping the screen advances the text). The only additions are the pause menu and layout settings above, which are our own code applied to each person's copy, never a copy of the game's code.
