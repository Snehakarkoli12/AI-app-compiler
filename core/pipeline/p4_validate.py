from pydantic import ValidationError
from core.pipeline.p5_repair import CompilerContext
from core.ir.base import CompilerDiagnostic
from core.ir.schemas import UnifiedApplicationIR
from engines.dependency import CompilerDependencyAnalyzer

class ValidationPass:
    async def execute(self, ctx: CompilerContext) -> CompilerContext:
        ctx.errors = []
        if not ctx.ir:
            return ctx

        # Step 1: Syntactic Verification via Pydantic Engine
        try:
            UnifiedApplicationIR(**ctx.ir.model_dump())
        except ValidationError as ex:
            for error in ex.errors():
                ctx.errors.append(CompilerDiagnostic(
                    layer="syntax",
                    path=".".join(str(loc) for loc in error["loc"]),
                    message=error["msg"],
                    context={"invalid_value": error.get("input")}
                ))
            return ctx

        # Step 2: Cross-layer Dependency Topology Checks
        graph = CompilerDependencyAnalyzer.build_graph(ctx.ir)
        for node in graph.nodes:
            if node.startswith("ui:"):
                for _, target_api_node in graph.out_edges(node):
                    if not graph.nodes[target_api_node]:  # Node key spawned but holds empty data dict
                        component_id = node.split(":")[1]
                        ctx.errors.append(CompilerDiagnostic(
                            layer="dependency",
                            path=f"ui.components.{component_id}.binds_to_api",
                            message=f"UI element component references an undefined API endpoint target: {target_api_node.replace('api:', '')}",
                            context={"broken_target": target_api_node}
                        ))
        return ctx