"""Local calendar boundaries for the host sampler."""
import datetime as dt
import os
from pathlib import Path
from zoneinfo import ZoneInfo

def zone_name():
    override = os.environ.get("TZ")
    if override:
        ZoneInfo(override)  # reject invalid zone names
        return override
    local = Path("/etc/localtime")
    root = Path("/usr/share/zoneinfo")
    if local.resolve().is_relative_to(root):
        return str(local.resolve().relative_to(root))
    if not local.exists():
        return "UTC"
    # Some distributions copy the zone file instead of symlinking it.
    data = local.read_bytes()
    for path in sorted(root.rglob("*")):
        if path.is_file() and path.read_bytes() == data:
            return str(path.relative_to(root))
    raise ValueError("Cannot identify /etc/localtime. Set TZ to an IANA zone.")

def buckets(now, name):
    current = dt.datetime.fromtimestamp(now, ZoneInfo(name))
    hour = current.replace(minute=0,second=0,microsecond=0)
    midnight = hour.replace(hour=0,fold=0)
    month = midnight.replace(day=1)
    return [('fiveminute',now//300*300,720),('hour',int(hour.timestamp()),96),
            ('day',int(midnight.timestamp()),62),('month',int(month.timestamp()),25)]
