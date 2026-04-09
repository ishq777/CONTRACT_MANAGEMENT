from sqlalchemy import ForeignKey, Column, String
from common.database import Base
from sqlalchemy.orm import relationship


class ContractClause(Base):
    __tablename__ = "t_contract_clauses"

    contract_id = Column(String, ForeignKey("t_contracts.id"), primary_key=True)
    clause_id = Column(String, ForeignKey("t_mandatory_clauses.id"), primary_key=True)

    contract = relationship("Contract", back_populates="clauses")
    clause = relationship("MandatoryClause", back_populates="contracts")