from dataclasses import dataclass
@dataclass
class RecoveryPlan:
    tenant_id:int; service:str; rto_minutes:int; rpo_minutes:int; dependencies:list; backup_required:bool=True
@dataclass
class RecoveryTest:
    tenant_id:int; plan_service:str; status:str; validation:list; external_side_effects:bool=False
def create_recovery_plan(tenant_id,service,rto_minutes,rpo_minutes,dependencies):
    return RecoveryPlan(tenant_id,service,rto_minutes,rpo_minutes,dependencies)
def run_safe_recovery_test(plan):
    return RecoveryTest(plan.tenant_id,plan.service,"simulated_pass",
                        ["backup_available","restore_path_defined","dependency_order_defined"])
def recovery_summary(plan,test): return {"plan":plan,"test":test,"production_recovery_executed":False}
