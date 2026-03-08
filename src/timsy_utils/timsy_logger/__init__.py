import os

# check if directory "logs" exists
if not os.path.isdir("logs"):
    os.makedirs("logs", exist_ok=True)

from ._constants import get_logger_initialized, set_logger_initialized
from .handler_config import LoggingHandlerConfig
from .handler_factory import HandlerFactory
from .handler_type import HandlerType
from .logging_broadcaster import LoggingBroadcaster
from .logging_misc import (
    InfoFilter,
    console_handler_factory,
    file_handler_factory,
    log_multiline,
    print_logger_details,
    queue_handler_factory,
    verify_log_folder,
)
from .timsy_logger import (
    getLogger,
    init_default_ipc_logger,
    init_default_listener_logger,
    init_handler_configs,
    init_root_logger,
)

init_root_logger()
