from typing import Dict, Any, List
from pydantic import BaseModel, Field
import jsonpatch
from jsonpath_ng import parse
from core.ir.base import CompilerDiagnostic
from core.ir.schemas import UnifiedApplicationIR

class CompilerContext(BaseModel):
    raw_input: str
    intent_tokens: Dict[str, Any] = Field(default_factory=dict)
    architecture_blueprint: Dict[str, Any] = Field(default_factory=dict)
    ir: UnifiedApplicationIR = None
    errors: List[CompilerDiagnostic] = Field(default_factory=list)
    repair_attempts: int = 0
    max_repairs: int = 3

class AutomatedRepairPass:
    async def execute(self, ctx: CompilerContext) -> CompilerContext:
        if not ctx.errors:
            return ctx

        ir_dict = ctx.ir.model_dump()

        for error in ctx.errors:
            # Safely navigate to the exact corrupted sub-tree branch using JSONPath mappings
            try:
                jsonpath_expression = parse(error.path)
                matches = jsonpath_expression.find(ir_dict)
                if not matches:
                    continue
                
                # Targeted sub-tree isolation
                corrupted_subtree = matches[0].value
                
                # Simulated Repair Rule Engine (In production, route this tiny sub-tree scope to the LLM)
                # For demonstration: If an API binding is broken, mock-rewrite it to a valid default endpoint path string
                if "binds_to_api" in error.path:
                    repaired_subtree = "GET:/api/orders"  # Mutated value correction matching valid path
                    
                    # Generate operational patch mapping
                    patch = jsonpatch.JsonPatch.from_diff({error.path.split('.')[-1]: corrupted_subtree}, {error.path.split('.')[-1]: repaired_subtree})
                    ir_dict = patch.apply(ir_dict)
            except Exception as patch_err:
                error.message = f"Failed to patch structural sub-tree seamlessly: {str(patch_err)}"
                return ctx

        # Reload modifications back into context object representation
        ctx.ir = UnifiedApplicationIR(**ir_dict)
        ctx.errors = []  # Empty exception pool to prepare for recursive pipeline validator rerun
        return ctx