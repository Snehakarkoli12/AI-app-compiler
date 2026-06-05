# core/pipeline/p3_codegen.py
import os
import streamlit as st
from pydantic import SecretStr
from langchain_openai import ChatOpenAI
from core.pipeline.p5_repair import CompilerContext
from core.ir.schemas import UnifiedApplicationIR
from core.ir.base import CompilerDiagnostic
from streamlit.errors import StreamlitSecretNotFoundError

def get_safeguarded_api_key_for_codegen() -> str:
    """Safely extracts the API Key for P3 without breaking headless pytest runs."""
    try:
        if st.secrets and "OPENAI_API_KEY" in st.secrets:
            return st.secrets["OPENAI_API_KEY"]
    except (StreamlitSecretNotFoundError, FileNotFoundError, KeyError, RuntimeError):
        pass
    return os.getenv("OPENAI_API_KEY", "")

class SchemaGenerationPass:
    def __init__(self):
        api_key = get_safeguarded_api_key_for_codegen()
        
        if not api_key:
            raise ValueError(
                "COMPILER ERROR: OpenRouter API Key missing. Please define 'OPENAI_API_KEY' "
                "inside your environment or '.streamlit/secrets.toml'."
            )

        # Satisfies Pylance type contracts using secure SecretStr wrapping
        secure_api_key = SecretStr(api_key)

        base_llm = ChatOpenAI(
            model="openai/gpt-oss-120b:free",
            api_key=secure_api_key,
            base_url="https://openrouter.ai/api/v1",
            temperature=0.1,
            default_headers={
                "HTTP-Referer": "https://localhost:8501",
                "X-Title": "AI App Compiler IDE"
            }
        )
        
        self.structured_compiler = base_llm.with_structured_output(
            schema=UnifiedApplicationIR,
            method="function_calling"
        )

    async def execute(self, ctx: CompilerContext) -> CompilerContext:
        if ctx.errors:
            return ctx

        compiler_instruction = (
            "You are the structural Code-Gen Pass (P3) of an AI App Compiler pipeline. "
            "Translate the raw natural language requirements directly into the requested schema fields.\n"
            "Do not output conversational prose. Fill out every property validation parameter cleanly."
        )

        try:
            compiled_ast = self.structured_compiler.invoke([
                {"role": "system", "content": compiler_instruction},
                {"role": "user", "content": f"Source specification text to process:\n{ctx.raw_input}"}
            ])

            # Resolve type validation mappings dynamically for strict validation
            if isinstance(compiled_ast, dict):
                ctx.ir = UnifiedApplicationIR(**compiled_ast)
            elif isinstance(compiled_ast, UnifiedApplicationIR):
                ctx.ir = compiled_ast
            else:
                raise TypeError(f"Compiler Pass yielded an unparseable asset type: {type(compiled_ast)}")

        except Exception as e:
            ctx.errors.append(CompilerDiagnostic(
                layer="syntax",
                path="root.langchain_codegen",
                message=f"Model execution or structural transformation pass rejected: {str(e)}"
            ))
            
        return ctx