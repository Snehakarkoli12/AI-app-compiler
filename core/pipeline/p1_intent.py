from core.ir.base import CompilerDiagnostic
from core.pipeline.p5_repair import CompilerContext

class IntentExtractionPass:
    async def execute(self, ctx: CompilerContext) -> CompilerContext:
        # Pass 1: Tag primary functional intent tokens from raw unstructured inputs
        if not ctx.raw_input.strip():
            ctx.errors.append(CompilerDiagnostic(
                layer="syntax",
                path="raw_input",
                message="Source requirement description is empty."
            ))
            return ctx
            
        ctx.intent_tokens = {
            "domain": "enterprise_resource",
            "detected_entities": ["users", "orders"]
        }
        return ctx