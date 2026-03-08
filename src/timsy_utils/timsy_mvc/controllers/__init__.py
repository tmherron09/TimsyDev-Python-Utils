"""timsy_mvc.controllers package

This package contains controller classes for the MVC pattern, including:
- AbstractController: Base class for controllers.
- HomeController: Controller for the home view.

Usage:
    from timsy_mvc.controllers import HomeController, AbstractController
"""

from .home import HomeController
from .main import AbstractController

__all__ = ["AbstractController", "HomeController"]

