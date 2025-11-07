import logging
from logging.handlers import RotatingFileHandler
import sys

from config import LoggingConfig

class Logger:

    def __init__(self, logger_config: LoggingConfig):
        self.logger = logging.getLogger('DDNSLogger')
        self.logger.setLevel(logging.DEBUG)

        handler = logging.StreamHandler(sys.stdout)
        formatter = logging.Formatter('[%(asctime)s] [%(levelname)s] %(message)s')
        handler.setFormatter(formatter)
        self.logger.addHandler(handler)

        if logger_config.log_file is not None:
            handler = RotatingFileHandler(logger_config.log_file, 'a', 2*1024*1024, 4)
            formatter = logging.Formatter('[%(asctime)s] [%(levelname)s] %(message)s')
            handler.setFormatter(formatter)
            self.logger.addHandler(handler)

    def info(self, message):
        self.logger.info(message)
        
    def warning(self, message):
        self.logger.warning(message)

