from pydantic import BaseModel

class TransactionSchema(BaseModel):
    step: int
    amount: float
    customer: int
    merchant: int
    gender_M: int
    age: int
    tx_count_last_5: int
    amount_sum_last_5: float
    time_since_last_tx: float
    is_new_merchant: int
