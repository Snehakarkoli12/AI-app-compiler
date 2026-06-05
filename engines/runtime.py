import os
import subprocess
from typing import Dict
from core.ir.schemas import UnifiedApplicationIR

class RuntimeVerifier:
    def __init__(self, output_dir: str = "dist"):
        self.output_dir = output_dir

    async def generate_and_verify(self, ir: UnifiedApplicationIR) -> Dict[str, str]:
        # 1. Create permanent directories on disk
        backend_dir = os.path.join(self.output_dir, "backend")
        frontend_dir = os.path.join(self.output_dir, "frontend")
        os.makedirs(backend_dir, exist_ok=True)
        os.makedirs(frontend_dir, exist_ok=True)

        # 2. Compile and save physical files
        sa_code = self._build_database_layer(ir)
        model_file_path = os.path.join(backend_dir, "models.py")
        with open(model_file_path, "w") as f:
            f.write(sa_code)

        nextjs_code = self._build_ui_layer(ir)
        ui_file_path = os.path.join(frontend_dir, "page.tsx")
        with open(ui_file_path, "w") as f:
            f.write(nextjs_code)

        # 3. Execute static code-compilation syntax checks
        try:
            subprocess.run(
                ["python", "-m", "py_compile", model_file_path],
                check=True, capture_output=True, text=True
            )
        except subprocess.CalledProcessError as compile_err:
            raise RuntimeError(f"Generated DB code failed native Python verification check: {compile_err.stderr}")

        return {
            "models.py": sa_code,
            "page.tsx": nextjs_code,
            "saved_location": os.path.abspath(self.output_dir)
        }

    def _build_database_layer(self, ir: UnifiedApplicationIR) -> str:
        lines = [
            "from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column",
            "from sqlalchemy import ForeignKey",
            "class Base(DeclarativeBase): pass\n"
        ]
        for table_name, fields in ir.database.tables.items():
            lines.append(f"class {table_name.capitalize()}Node(Base):")
            lines.append(f"    __tablename__ = '{table_name}'")
            for field in fields:
                if field.is_primary_key:
                    lines.append(f"    {field.name}: Mapped[int] = mapped_column(primary_key=True)")
                elif field.references:
                    lines.append(f"    {field.name}: Mapped[int] = mapped_column(ForeignKey('{field.references}'))")
                else:
                    mapped_type = "int" if field.type == "integer" else "str"
                    lines.append(f"    {field.name}: Mapped[{mapped_type}] = mapped_column(nullable={field.is_nullable})")
            lines.append("")
        return "\n".join(lines)

    def _build_ui_layer(self, ir: UnifiedApplicationIR) -> str:
        return (
            "import React from 'react';\n\n"
            f"export default function {ir.app_name}Dashboard() {{\n"
            "    return (<div className='p-6'>Compiled UI Interface Sandbox</div>);\n"
            "}"
        )