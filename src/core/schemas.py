from pydantic import BaseModel, Field

class CodeAnalysisResult(BaseModel):
    comments: str = Field(description="Review of code about the quality and analysis potential problem")
    recommandations: str = Field(description="Recommandations to improve code quality")
    code_quality: float = Field(
        ge=0,
        le=1,
        description="quality score of code (0 to 1 in float)"
    )

class GeneratedTestResult(BaseModel):
    test: str = Field(description="Python format with correct linting ready to be compiled ! Import lib and comment with '#' to precise if needed")

class TestExplanationResult(BaseModel):
    translated_text: str = Field(description="Texte traduit en anglais")