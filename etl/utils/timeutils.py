# etl/utils/timeutils.py
from datetime import datetime
import pytz, yaml, os

_TZ = None
_CFG = None

def _load_cfg():
    global _CFG
    if _CFG is None:
        with open(os.path.join(os.path.dirname(__file__), "..", "..", "config", "config.yml"), "r") as f:
            _CFG = yaml.safe_load(f)
    return _CFG


def tznow() -> datetime:
    cfg = _load_cfg()
    tz = pytz.timezone(cfg.get("fuso", "America/Sao_Paulo"))
    return datetime.now(tz)


def get_cfg():
    return _load_cfg()