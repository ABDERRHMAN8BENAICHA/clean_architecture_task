from dataclasses import dataclass
from typing import Optional


@dataclass
class SavingUserViewModel:
    user_id: Optional[int]
    message: str
