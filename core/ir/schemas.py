from typing import List, Dict, Literal, Optional, Any
from pydantic import Field
from core.ir.base import ASTNode

class FieldDefinition(ASTNode):
    name: str = Field(..., pattern=r"^[a-z_][a-z0-9_]*$")
    type: Literal["string", "integer", "boolean", "datetime", "float"]
    is_primary_key: bool = False
    is_nullable: bool = True
    references: Optional[str] = Field(None, description="Format: table_name.field_name")

class DatabaseSchema(ASTNode):
    tables: Dict[str, List[FieldDefinition]]

class EndpointDefinition(ASTNode):
    path: str = Field(..., pattern=r"^/[a-zA-Z0-9_\-/{}]+$")
    method: Literal["GET", "POST", "PUT", "DELETE"]
    request_body_ref: Optional[str] = Field(None, description="Points to a DB table name")
    response_body_ref: str = Field(..., description="Points to a DB table name")
    auth_required: bool = True

class APISchema(ASTNode):
    endpoints: List[EndpointDefinition]

class UIComponent(ASTNode):
    id: str
    type: Literal["Form", "Table", "Navbar", "CardGrid"]
    binds_to_api: str = Field(..., description="Format: METHOD:/path, e.g., GET:/api/users")

class UISchema(ASTNode):
    layout: Literal["dashboard", "landing", "wizard"]
    components: Dict[str, UIComponent]

class UnifiedApplicationIR(ASTNode):
    app_name: str
    database: DatabaseSchema
    api: APISchema
    ui: UISchema
    auth_rules: Dict[str, Any] = Field(default_factory=dict)