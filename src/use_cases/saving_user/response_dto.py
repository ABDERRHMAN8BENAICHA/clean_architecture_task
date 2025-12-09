from dataclasses import dataclass


@dataclass
class SavingUserResponseDTO:
    """Data Transfer Object returned by the SavingUser use case."""
    user_id: int
