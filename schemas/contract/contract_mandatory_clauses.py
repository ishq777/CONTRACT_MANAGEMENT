from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime


class ContractMandatoryClauseBase(BaseModel):
    clause_name: str
    description: Optional[str] = None
    clause_content: Optional[str] = None
    category_id: str = None
    status_id: str = None


class CreateContractMandatoryClause(ContractMandatoryClauseBase):
    pass


class BulkCreateContractMandatoryClauses(BaseModel):
    clauses: List[CreateContractMandatoryClause]


class ContractMandatoryClauseResponse(ContractMandatoryClauseBase):
    id: str
    contract_id: str
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True