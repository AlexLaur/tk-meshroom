# -*- coding: utf-8 -*-
#
# - menu.py -
#
# Copyright (c) 2025 Alexandre Laurette
#
# Permission is hereby granted, free of charge, to any person obtaining a copy
# of this software and associated documentation files (the "Software"), to deal
# in the Software without restriction, including without limitation the rights
# to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
# copies of the Software, and to permit persons to whom the Software is
# furnished to do so, subject to the following conditions:
#
# The above copyright notice and this permission notice shall be included in all
# copies or substantial portions of the Software.
#
# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
# IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
# FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
# AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
# LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
# OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
# SOFTWARE.
#
# Your use of the Shotgun Pipeline Toolkit is governed by the applicable
# license agreement between you and Autodesk / Shotgun.
#

import sgtk

from PySide6 import QtWidgets

from meshroom.ui.menu import Menu, MeshroomMenuManager

MENU_NAME = "Flow Production Tracking"


def jump_to_sg(engine):
    sgtk.util.open_url_in_browser(engine.context.shotgun_url)


def jump_to_fs(engine):
    paths = engine.context.filesystem_locations
    if not paths:
        show_warning(f"{engine.context} has no folder on disk.")
    for path in paths:
        sgtk.util.filesystem.open_file_browser(path)


def add_button(menu, name, action=None):
    """Add a button which only works once the Toolkit engine is started.

    :param menu: The menu to add the button to
    :param name: The displayed name
    :param action: The function to call with the engine. By default, run the
        Toolkit command with the same name.
    """

    def callback(*_, **__):
        engine = sgtk.platform.current_engine()
        if not engine:
            show_warning("The Toolkit engine is not started.")
        elif action:
            action(engine)
        elif name in engine.commands:
            engine.commands[name]["callback"]()
        else:
            show_warning(f"'{name}' is not available in {engine.context}.")

    menu.addButton(name, callback)


def show_warning(message):
    QtWidgets.QMessageBox.warning(None, MENU_NAME, message)


menu = Menu(MENU_NAME)
add_button(menu, "File Open...")
add_button(menu, "File Save...")
add_button(menu, "Publish...")
menu.addSeparator()
add_button(menu, "Jump to Flow Production Tracking", jump_to_sg)
add_button(menu, "Jump to File System", jump_to_fs)
add_button(menu, "Open Log Folder")
add_button(menu, "Work Area Info...")
MeshroomMenuManager.registerMenu(menu)
