# Template: Application Entry Point

"""
This is a template for the main entry point of a Tkinter MVC application.
Instantiate your Model, View, and Controller here, then start the main loop.
"""

# from template.controller import ControllerBase
# from template.model import ModelBase
# from template.view import ViewBase

from .controller import ControllerBase
from .model import ModelBase
from .view import ViewBase


def main():
    # Replace ModelBase, ViewBase, ControllerBase with your concrete classes
    model = ModelBase()
    root = ...  # Create your Tk root window here
    view = ViewBase(root)
    controller = ControllerBase(model, view)  # noqa: F841 - TODO placeholder for controller.start()/lifecycle wiring
    # Optionally, call controller.start() or similar
    root.mainloop()

if __name__ == "__main__":
    main()
