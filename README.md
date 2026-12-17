# Toolkit Engine for Meshroom

![Supported Meshroom versions: 2026](https://img.shields.io/badge/Meshroom-2026-blue "Support Meshroom versions")
[![Supported Python versions: 3.11](https://img.shields.io/badge/Python-3.11-blue?logo=python&logoColor=f5f5f5)](https://www.python.org/ "Supported Python versions")


## Documentation
This repository is a part of the Flow Production Tracking Toolkit.

- For more information about this app and for release notes, *see the wiki section*.
- For general information and documentation, click here: https://help.autodesk.com/view/SGDEV/ENU/?contextId=SA_INTEGRATIONS_USER_GUIDE
- For information about Flow Production Tracking in general, click here: https://www.autodesk.com/products/flow-production-tracking/overview

## Using this app in your Setup

To use this engine, you can add the `startup` folder path to the `MESHROOM_PLUGINS_PATH` environment variable.

If your setup already has its own plugin starting the engine, do not add the `startup` folder: only one launcher must be used.
Copy `startup/meshroom/menu.py` at the root of the `meshroom` folder of your plugin instead.

### Menu

The menu is declared in `startup/meshroom/menu.py`. To display the command of another Toolkit app, add a button with the name of this command.

## Have a Question?
Don't hesitate to contact us at https://www.autodesk.com/support