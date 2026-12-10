import os
import platform
import shlex
import shutil
import subprocess
# Under The Creative Commons ShareAlike 4.0 International License.
#Feel Free To ReDistrubute, Modify, And Share This Code. Just Give Credit To Me! @tuxlarper
#Orginal Github Repo: github.com/Tuxlarper/Packed-Quickgrabber
print("Welcome To Packed-QuickGrabber Gentoo Emerge-Binary Autoinstaller!")
print("Developed By Tuxlarper And Fully Open Source. Made With Love")
print("This installer is for Gentoo and Gentoo-based distributions only.")
print("Builds At github.com/Tuxlarper/Packed-Quickgrabber")
print("Under Creative Commons ShareAlike 4.0 International License.")

 answer = ask_yes_no("Are You Using A Gentoo Or Gentoo Based System And Agree To The Projects License? Which Can Be Read At https://creativecommons.org/licenses/by-sa/4.0/")
    if answer in ("no", "n"):
        print("You Must Be using A Gentoo Or Gentoo Based System, View Our Other Scripts At github.com/Tuxlarper/Packed-Quickgrabber as your distro or os may still be supported.")
        