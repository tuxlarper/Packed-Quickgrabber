#boo
import hashlib
import platform
import shutil
import subprocess
import sys
import tempfile
import urllib.request
# Under The Creative Commons ShareAlike 4.0 International License.
# Feel Free To Redistribute, Modify, And Share This Code. Just Give Credit To Me! @tuxlarper
# Original Github Repo: github.com/Tuxlarper/Packed-QuickGrabber
#
# THIS VERSION IS DEVELOPED FULLY BY AI. DO NOT EXECUTE BEFIRE RUNNING AS CONTENTS HAVE NOT FULLY VERIFIED. RUNNING THIS SCRIPT MAY CAUSE DAMAGE TO YOUR SYSTEM. USE AT YOUR OWN RISK.
# Windows version of Packed-QuickGrabber.
# Uses winget (Windows Package Manager, built into Windows 10 and 11)
# instead of pacman / apt. Run this normally, NOT as Administrator:
# winget asks for permission per app when it needs it, and Spotify
# refuses to install from an Administrator window.
#
# Skipped from the Linux scripts on purpose:
# - Wine, Lutris and Flatpak/Flathub are Linux-only.
# - ClamAV is skipped too - Windows Defender already covers antivirus
#   on Windows. Install it separately if you really want it.

SPICETIFY_INSTALLER_URL = (
    "https://raw.githubusercontent.com/spicetify/cli/"
    "d095d83daa2cc1efd4f5d9cf7dc2687dcc204d6d/install.ps1"
)

# Pinned to the same spicetify/cli commit as the Arch script uses for
# install.sh (d095d83daa2cc1efd4f5d9cf7dc2687dcc204d6d).
# Checked 2026-11-28: SHA256 of install.ps1 at that commit.
SPICETIFY_INSTALLER_SHA256 = (
    "e65d1651dc6e3eacbcb58a56f2979f75ad1af16423b114d78d411312c0a8e22e"
)


def print(param):
    pass


print("QuickGrabber Windows Winget Installer")
print("Developed By Tuxlarper And Fully Open Source. Made With Love")
print("This installer is for Windows 10 and Windows 11 only.")
print("Builds At github.com/Tuxlarper/Packed-QuickGrabber")
print("Under Creative Commons ShareAlike 4.0 International License.")


def ask_yes_no(prompt):
    """Ask for a yes/no response and repeat until it is valid."""
    answer = input(prompt).strip().lower()
    while answer not in ("yes", "y", "no", "n"):
        answer = input("Please enter yes or no: ").strip().lower()
    return answer


def is_windows():
    return platform.system() == "Windows"


def is_admin():
    """Return True if this script is running elevated, else False."""
    try:
        import ctypes

        return bool(ctypes.windll.shell32.IsUserAnAdmin())
    except (AttributeError, OSError, ImportError):
        return False


def package_is_available(package_id):
    """Return whether winget knows this exact package id."""
    result = subprocess.run(
        [
            "winget",
            "show",
            "--id",
            package_id,
            "--exact",
            "--source",
            "winget",
            "--accept-source-agreements",
        ],
        check=False,
        capture_output=True,
        text=True,
    )
    return result.returncode == 0


def run_winget(package_id):
    """Install one package with winget."""
    result = subprocess.run(
        [
            "winget",
            "install",
            "--id",
            package_id,
            "--exact",
            "--source",
            "winget",
            "--silent",
            "--accept-package-agreements",
            "--accept-source-agreements",
            "--disable-interactivity",
        ],
        check=False,
    )
    if result.returncode != 0:
        print(f"Command failed with exit code {result.returncode}: winget install {package_id}")
    return result


def offer_package(prompt, package_id):
    answer = ask_yes_no(prompt)
    if answer in ("yes", "y"):
        if not package_is_available(package_id):
            print(
                f"Package '{package_id}' is unavailable from winget. "
                "Check the id with 'winget search' and try again."
            )
            return
        print("Continuing...")
        run_winget(package_id)
    else:
        print("Skipped.")


def offer_spicetify():
    answer = ask_yes_no("Would You Like Spicetify? (official script)(yes/no): ")
    if answer not in ("yes", "y"):
        print("Skipped.")
        return

    print("Downloading...")
    try:
        with urllib.request.urlopen(SPICETIFY_INSTALLER_URL, timeout=60) as response:
            installer = response.read()
    except OSError as exc:
        print(f"Failed to download the Spicetify installer: {exc}")
        return

    if hashlib.sha256(installer).hexdigest() != SPICETIFY_INSTALLER_SHA256:
        print(
            "Spicetify installer integrity check failed; "
            "refusing to run it."
        )
        return

    powershell = shutil.which("powershell") or shutil.which("pwsh")
    if powershell is None:
        print("PowerShell is not installed. Installation cancelled.")
        return

    print("Continuing...")
    with tempfile.NamedTemporaryFile(
        suffix=".ps1", delete=False, mode="wb"
    ) as temp_file:
        temp_file.write(installer)
        temp_path = temp_file.name

    result = subprocess.run(
        [
            powershell,
            "-NoProfile",
            "-ExecutionPolicy",
            "Bypass",
            "-File",
            temp_path,
        ],
        check=False,
    )
    if result.returncode != 0:
        print(f"Spicetify installer failed with exit code {result.returncode}.")


can_continue = ask_yes_no("Do you know what this script will do? (yes/no): ")

if can_continue in ("no", "n"):
    print("Please read about the script before continuing:")
    print("https://github.com/Tuxlarper/Packed-QuickGrabber")
    print("Installation cancelled.")
else:
    print("This script will install the following applications:")
    print("Applications will be listed as you go.")

    proceed = ask_yes_no("Do you understand and still want to proceed? (yes/no): ")
    if proceed in ("no", "n"):
        print("Installation cancelled.")
    else:
        if not is_windows():
            print(
                "Unsupported operating system. This installer only supports "
                "Windows 10 and Windows 11 or any other windows versions whick have winget installed."
            )
            raise SystemExit(1)
        elif shutil.which("winget") is None:
            print(
                "winget is not installed. Install App Installer from the "
                "Microsoft Store, then run this script again."
            )
            raise SystemExit(1)
        elif is_admin():
            print(
                "You are running this as Administrator. winget will ask for "
                "permission per app when it needs it, and Spotify refuses to "
                "install from an Administrator window."
            )
            admin_answer = ask_yes_no(
                "Continue anyway as Administrator? (yes/no): "
            )
            if admin_answer in ("no", "n"):
                print(
                    "Installation cancelled. Run this normally, "
                    "not as Administrator."
                )
                raise SystemExit(1)

        offer_package("Would You Like Firefox? (extra) (yes/no): ", "Mozilla.Firefox")

        answer = ask_yes_no(
            "Would You Like To Upgrade All Installed Apps? (extra & core)(yes/no): "
        )
        if answer in ("yes", "y"):
            print("Continuing...")
            result = subprocess.run(
                [
                    "winget",
                    "upgrade",
                    "--all",
                    "--silent",
                    "--accept-package-agreements",
                    "--accept-source-agreements",
                    "--disable-interactivity",
                ],
                check=False,
            )
            if result.returncode != 0:
                print(f"Command failed with exit code {result.returncode}: winget upgrade --all")
        else:
            print("Skipped.")

        offer_package(
            "Would You Like fastfetch? (extra) (yes/no): ", "Fastfetch-cli.Fastfetch"
        )
        offer_package("Would You Like Discord? (extra)(yes/no): ", "Discord.Discord")
        offer_package(
            "Would You Like Mullvad VPN? (extra)(yes/no): ", "MullvadVPN.MullvadVPN"
        )
        offer_package("Would You Like Steam? (extra)(yes/no): ", "Valve.Steam")
        offer_package("Would You Like Spotify? (extra)(yes/no): ", "Spotify.Spotify")
        offer_package(
            "Would You Like LibreWolf? (extra)(yes/no): ", "LibreWolf.LibreWolf"
        )
        offer_package("Would You Like OBS Studio? (extra)(yes/no): ", "OBSProject.OBSStudio")
        offer_package("Would You Like GIMP? (extra)(yes/no): ", "GIMP.GIMP")
        offer_package("Would You Like Inkscape? (extra)(yes/no): ", "Inkscape.Inkscape")
        offer_package("Would You Like Blender? (extra)(yes/no): ", "BlenderFoundation.Blender")
        offer_package("Would You Like Syncthing? (extra)(yes/no): ", "Syncthing.Syncthing")
        offer_package(
            "Would You Like Gpg4win (includes KleoPatra)? (extra)(yes/no): ",
            "GnuPG.Gpg4win",
        )
        offer_package("Would You Like Kdenlive? (extra)(yes/no): ", "KDE.Kdenlive")
        offer_package("Would You Like Krita? (extra)(yes/no): ", "KDE.Krita")
        offer_package("Would You Like Audacity? (extra)(yes/no): ", "Audacity.Audacity")

        # Spicetify needs Spotify first, and it installs as your normal
        # user, not as Administrator - same as the Linux script.
        offer_spicetify()

        print("Done. Check above for anything that was skipped or failed.")

       
