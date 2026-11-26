# MilkOutsideiOS

A guide to playing **Milk outside a bag of milk outside a bag of milk** (and soon **Milk inside a bag of milk inside a bag of milk**) on iPhone or iPad, using **your own Steam copy** of the game.

> [!IMPORTANT]
> This repository contains **no game files** and never will. You must have bought the game on Steam. This guide explains how to build the iOS app yourself, on your own Mac, from your own files.

---

## Contents

1. [Legal disclaimer](#legal-disclaimer)
2. [Requirements](#requirements)
3. [Step 1: Install Ren'Py 7.5.3](#step-1-install-renpy-753)
4. [Step 2: Install iOS support](#step-2-install-ios-support)
5. [Step 3: Copy the `game` folder](#step-3-copy-the-game-folder)
6. [Step 4: Create the Xcode project](#step-4-create-the-xcode-project)
7. [Step 5: Sign the app in Xcode](#step-5-sign-the-app-in-xcode)
8. [Step 6: Prepare your iPhone](#step-6-prepare-your-iphone)
9. [Step 7: Install and launch the game](#step-7-install-and-launch-the-game)
10. [Troubleshooting](#troubleshooting)
11. [Milk inside a bag of milk](#milk-inside-a-bag-of-milk)
12. [Contributing](#contributing)

---

## Legal disclaimer

- This project is **unofficial**. It is not affiliated with, endorsed by, or supported by Nikita Kryukov or by the games' publishers or distributors.
- **You must own the game** (bought on Steam or elsewhere) to follow this guide.
- **No game files are distributed here**: no scripts (`.rpy`, `.rpyc`), no archives (`.rpa`), no images, no audio, and no generated Xcode project (it contains the game).
- The app you build is **for your personal use only**. Do not share it, upload it, or publish it on the App Store.
- If you enjoy the game, support its author by buying it.

This guide is provided as is, without any warranty. Use it at your own risk.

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
| The app crashes or shows a black screen on launch | Make sure you copied **the `game` folder itself** (with the `.rpa`/`.rpyc` files inside), not just its contents or its parent folder. Then run **Update Xcode Project** and rebuild. Also test the project on the Mac (*Launch Project*). |

For any other problem, open an issue on this repository with your macOS, Xcode, and iOS versions and the exact error message. **Never attach game files.**

---

## Milk inside a bag of milk

The same method should also work for **Milk inside a bag of milk inside a bag of milk**: repeat Steps 3 to 7 with a project named, for example, `MilkInside` and a different Bundle Identifier (`com.yourname.milkinside`). This has not been tested yet; feedback is welcome.

---

## Contributing

Fixes and improvements to the guide are welcome (pull requests or issues).

One absolute rule: **no game files** in this repository (scripts, archives, images, audio, generated Xcode projects). The `.gitignore` blocks most of these files, but always check what you are adding with `git status` before every commit.

No touch-control adaptation is provided for now: Ren'Py already handles touch input (tapping the screen advances the text). If adjustments are proposed in the future, they must take the form of settings that each person applies to their own copy, without ever copying any of the game's code.
