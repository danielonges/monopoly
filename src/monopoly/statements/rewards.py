from dataclasses import dataclass, field


@dataclass
class RewardsEntry:
    reward_type: str
    opening_balance: float
    earned: float
    bonus_earned: float
    adjusted: float
    used: float
    expired: float
    closing_balance: float
    expiring: float | None = field(default=None)
    expiry_date: str | None = field(default=None)
