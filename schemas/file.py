from enum import IntEnum

class FileStatus(IntEnum):
    OK = 0
    DATABASE_MISSING = 1
    PHYSICAL_MISSING = 2