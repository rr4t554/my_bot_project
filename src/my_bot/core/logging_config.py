import logging
import sys
from logging.handlers import RotatingFileHandler

def setup_logging(level=logging.INFO, logfile=None):
    root = logging.getLogger()
    root.setLevel(level)

    fmt = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')

    handler = logging.StreamHandler(sys.stdout)
    handler.setFormatter(fmt)
    root.addHandler(handler)

    if logfile:
        fh = RotatingFileHandler(logfile, maxBytes=10_000_000, backupCount=3)
        fh.setFormatter(fmt)
        root.addHandler(fh)
