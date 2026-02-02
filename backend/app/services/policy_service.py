from app.models.lender import PolicyRule

def get_rules_for_lender(db, lender_id: int):
    return db.query(PolicyRule).filter(PolicyRule.lender_id == lender_id).all()
