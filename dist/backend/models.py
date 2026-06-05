from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import ForeignKey
class Base(DeclarativeBase): pass

class InventoryNode(Base):
    __tablename__ = 'inventory'

class SuppliersNode(Base):
    __tablename__ = 'suppliers'
