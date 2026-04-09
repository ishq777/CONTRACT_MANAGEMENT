from enum import Enum

class ModuleType(str, Enum):
    MANDATORY_CLAUSE = "mandatory_clause"
    SCHEDULE_OF_AUTHORITY = "schedule_of_authority"
    TEMPLATE = "template"
    SIGNATURE = "signature"
    CONTRACT = "contract"
    DELIVERABLE = "deliverable"
    
