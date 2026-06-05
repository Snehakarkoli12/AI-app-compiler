from typing import List, Dict, Any, Callable
from core.ir.schemas import UnifiedApplicationIR

class CompilerTestSuite:
    """Deterministic validation testing matrix checking structural precision metrics."""
    def __init__(self):
        self.assertions: List[Callable[[UnifiedApplicationIR], bool]] = [
            lambda ir: len(ir.database.tables) > 0,
            lambda ir: len(ir.api.endpoints) > 0,
            lambda ir: ir.app_name != ""
        ]

    def run_evaluations(self, ir: UnifiedApplicationIR) -> Dict[str, Any]:
        passed = 0
        for idx, assertion in enumerate(self.assertions):
            try:
                if assertion(ir):
                    passed += 1
            except Exception:
                continue
                
        return {
            "score": passed / len(self.assertions),
            "total_assertions_checked": len(self.assertions),
            "status": "PASS" if passed == len(self.assertions) else "FAIL"
        }