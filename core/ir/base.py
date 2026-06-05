from typing import Dict, Any, List
from pydantic import BaseModel, Field

class ASTNode(BaseModel):
    """Abstract Base Node for all Intermediate Representation sub-trees."""
    metadata: Dict[str, Any] = Field(default_factory=dict)

class CompilerDiagnostic(BaseModel):
    """Standardized error tracking layout used across passes for targeted repairs."""
    layer: str  # e.g., "syntax", "semantic", "dependency"
    path: str   # Dot-notated JSON path to the breaking field (e.g., "ui.components.submit_btn.binds_to_api")
    message: str
    context: Dict[str, Any] = Field(default_factory=dict)