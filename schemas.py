
from typing import Literal

from pydantic import BaseModel


class CVDecision(BaseModel):
    decision: Literal["APTO", "DESCARTAR", "REVISAR"]
