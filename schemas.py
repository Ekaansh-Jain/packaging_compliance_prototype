from typing import List, Optional, Literal
from pydantic import BaseModel, Field

# -------------------------
# 1. Product Information
# -------------------------
class ProductInfo(BaseModel):
    product_name: Optional[str] = Field(None, description="Identified product name.")
    brand: Optional[str] = Field(None, description="Identified brand/logo.")
    category: Optional[str] = Field(None, description="Inferred category (e.g., Cereal, Energy Drink).")
    ingredients: List[str] = Field(default_factory=list, description="Ingredients detected in text.")
    detected_allergens: List[str] = Field(
        default_factory=list, 
        description="Best-effort detection of allergens from text or visual symbols."
    )

# -------------------------
# 2. Claims Analysis
# -------------------------
class Claim(BaseModel):
    text: str = Field(..., description="Verbatim claim text.")
    claim_type: Literal["marketing", "health", "performance", "safety", "quality", "comparative", "other"]
    location: Literal["front_panel", "back_panel", "side_panel", "footer_legal", "nutrition_table", "unknown"]
    visual_prominence: Literal["high", "medium", "low"] = Field(
        ..., description="Visual dominance based on font size and placement."
    )

# -------------------------
# 3. Compliance Risks
# -------------------------
class Risk(BaseModel):
    category: Literal[
        "potentially_misleading",       # Use instead of 'misleading_claim'
        "health_claim_risk",            # Use instead of 'unsubstantiated'
        "missing_information",          # Use instead of 'missing_disclaimer'
        "allergen_risk",                # Use instead of 'allergen_hazard'
        "regulatory_attention_needed"   # Use instead of 'regulatory_violation'
    ]
    issue: str = Field(..., description="Concise title of the flagged risk.")
    description: str = Field(..., description="Details on why this area needs human review.")
    severity: Literal["low", "medium", "high"]
    related_claim: Optional[str] = Field(None, description="The claim associated with this risk.")
    suggested_action: str = Field(
        ..., description="High-level corrective step (e.g., 'Consider adding clarifying text')."
    )
    confidence_score: float = Field(
        ..., description="Model certainty of this finding (0.0 - 1.0)."
    )

# -------------------------
# 4. Final Output Schema
# -------------------------
class ComplianceResult(BaseModel):
    product_info: ProductInfo
    claims: List[Claim]
    risks: List[Risk]
    overall_risk_score: int = Field(..., ge=0, le=100, description="0=Safe, 100=Critical Review Needed.")
    summary: str = Field(..., description="Plain-English summary for non-legal stakeholders.")