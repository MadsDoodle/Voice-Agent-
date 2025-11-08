"""Skills: executable actions the assistant can perform"""

from .browser import BrowserSkill
from .search import SearchSkill
from .os_control import OSControlSkill

__all__ = ["BrowserSkill", "SearchSkill", "OSControlSkill"]
