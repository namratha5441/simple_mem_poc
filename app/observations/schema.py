from typing import Any, Literal

from pydantic import BaseModel, Field


IssueType = Literal[
    "spill",
    "dirty_shelf",
    "blocked_aisle",
    "damaged_rack",
    "misplaced_items"
]

Severity = Literal[
    "low",
    "medium",
    "high",
    "critical"
]


class Issue(BaseModel):

    issue_type: IssueType
    severity: Severity
    confidence: float = Field(
        ge=0.0,
        le=1.0
    )
    description: str


class Observation(BaseModel):

    scene_type: str
    objects: list[Any] = Field(
        default_factory=list
    )
    issues: list[Issue] = Field(
        default_factory=list
    )


def validate_observation(data):

    observation = Observation.model_validate(
        data
    )

    return observation.model_dump()
