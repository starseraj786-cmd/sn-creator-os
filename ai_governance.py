from dataclasses import dataclass
@dataclass
class AIRecommendation:
    tenant_id:int; recommendation:str; confidence:float; evidence:list
    requires_human_approval:bool=True; external_side_effects:bool=False
def analyze_risk(tenant_id,risk,evidence):
    sev=str(risk.get("severity","unknown")).lower()
    return AIRecommendation(tenant_id,f"Prioritize investigation of '{risk.get('title','Unnamed risk')}'.",
                            .85 if sev in {"critical","high"} and evidence else .60,evidence)
def safe_decision_gate(rec,approved):
    return {"approved":bool(approved),"external_side_effects":False,
            "requires_human_approval":True,"recommendation":rec}
