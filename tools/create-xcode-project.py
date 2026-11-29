# Creates the MilkLauncher Xcode project without the Ren'Py launcher's GUI.
#
# Run it with the Python bundled in the Ren'Py 7.5.3 SDK, from the SDK folder:
#   lib/py2-linux-x86_64/python <this file> <sdk> <destination>
#
# The GUI does the same thing with "iOS > Create Xcode Project". After this,
# fill the project with "renpy.sh launcher ios_populate <project> <destination>".

from __future__ import print_function

import os
import sys

sdk = os.path.abspath(sys.argv[1])
dest = os.path.abspath(sys.argv[2])

sys.path.insert(0, sdk)
sys.path.insert(0, os.path.join(sdk, "renios", "buildlib"))

import renios.create  # noqa: E402

renios.create.RENIOS = os.path.join(sdk, "renios")


class Interface(object):

    def info(self, message):
        print(message)

    def success(self, message):
        print(message)

    def fail(self, message):
        print("Error:", message, file=sys.stderr)
        sys.exit(1)


renios.create.create_project(Interface(), dest, "MilkLauncher", "1.0")
