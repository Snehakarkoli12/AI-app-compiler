# tests/test_compiler_matrix.py
import pytest
from core.compiler import ApplicationCompilerPipeline

@pytest.mark.asyncio
async def test_compiler_output_invariants():
    # 1. Instantiate inside the active async test loop context
    pipeline = ApplicationCompilerPipeline()
    test_requirements = "Build a tracking app with an inventory table and a suppliers table."
    
    # 2. Direct clean await - NO asyncio.run() wrapping allowed here
    result_artifacts = await pipeline.compile(test_requirements)
    
    # 3. Validation assertions
    assert "models.py" in result_artifacts
    assert "page.tsx" in result_artifacts
    assert "saved_location" in result_artifacts