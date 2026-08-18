from dataclasses import dataclass
@dataclass
class DataPolicy:
    tenant_id:int; classification:str; retention_days:int
    encryption_required:bool=True; deletion_allowed:bool=True
def classify_data(tenant_id,classification,retention_days,encryption_required=True):
    if classification not in {"public","internal","confidential","restricted"}: raise ValueError("invalid classification")
    if retention_days<0: raise ValueError("retention_days must be non-negative")
    return DataPolicy(tenant_id,classification,retention_days,encryption_required)
def can_access(p,actor_tenant_id,actor_clearance):
    levels={"public":0,"internal":1,"confidential":2,"restricted":3}
    return actor_tenant_id==p.tenant_id and levels.get(actor_clearance,-1)>=levels[p.classification]
def anonymize_record(record,fields=("email","phone","name")):
    r=dict(record)
    for f in fields:
        if f in r:r[f]="[REDACTED]"
    return r
def deletion_eligible(p,age_days): return p.deletion_allowed and age_days>=p.retention_days
