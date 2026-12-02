"""Parameterized workshop routing for a synthetic, in-memory demo."""
from dataclasses import dataclass
from enum import StrEnum


class Action(StrEnum):
    WORKSHOP = "return_to_workshop"
    CONSOLIDATE = "recommend_consolidation"
    DISCARD = "route_to_discard"
    SAMPLES = "route_to_samples"
    WAREHOUSE = "route_to_warehouse"
    FULFILL = "fulfill_from_workshop"
    REQUEST = "request_from_warehouse"
    REVIEW = "manual_review"


@dataclass(frozen=True)
class Material:
    active: bool
    available: int
    workshop_limit: int
    discard_limit: int = 0
    sample_limit: int = 0
    has_warehouse_destination: bool = False

    def __post_init__(self):
        counts = (self.available, self.workshop_limit, self.discard_limit, self.sample_limit)
        if any(type(value) is not int or value < 0 for value in counts):
            raise ValueError("Material quantities must be non-negative integers")


@dataclass(frozen=True)
class Decision:
    action: Action
    quantity: int
    proposed_workshop_balance: int


def _validate_request(quantity: int) -> None:
    if type(quantity) is not int or quantity <= 0:
        raise ValueError("Movement quantity must be a positive integer")


def decide_return(material: Material, quantity: int) -> Decision:
    _validate_request(quantity)
    if material.active:
        balance = material.available + quantity
        action = Action.CONSOLIDATE if balance > material.workshop_limit else Action.WORKSHOP
        return Decision(action, quantity, balance)
    if quantity <= material.discard_limit:
        action = Action.DISCARD
    elif quantity <= material.sample_limit:
        action = Action.SAMPLES
    elif material.has_warehouse_destination:
        action = Action.WAREHOUSE
    else:
        action = Action.REVIEW
    return Decision(action, quantity, material.available)


def decide_request(material: Material, quantity: int) -> Decision:
    _validate_request(quantity)
    if material.active and quantity <= material.available:
        return Decision(Action.FULFILL, quantity, material.available - quantity)
    return Decision(Action.REQUEST, quantity, material.available)
