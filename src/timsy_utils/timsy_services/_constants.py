from .ConfigService import ConfigService

# from . import LoggerService  # TODO: Module not implemented yet

_default_factories = {
    "ConfigService": ConfigService.default_factory,
    # "LoggerService": LoggerService.default_factory  # TODO: Add when LoggerService is implemented
}
