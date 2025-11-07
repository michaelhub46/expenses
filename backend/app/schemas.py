from pydantic import BaseModel, Field, field_validator
from bson import ObjectId

class VendorModel(BaseModel):
    """Model for vendor data from MongoDB."""
    id: str = Field(alias="_id")
    name: str
    
    class Config:
        populate_by_name = True
        json_encoders = {ObjectId: str}
    
    @field_validator('id', mode='before')
    @classmethod
    def convert_objectid_to_str(cls, v):
        return str(v) if isinstance(v, ObjectId) else v


class ExpenseModel(BaseModel):
    """Model for expense data from MongoDB."""
    id: str = Field(alias="_id")
    year: int
    month: str
    vendor_id: str = Field(alias="vendor_id")
    gl_account: str = Field(alias="gl_account")
    amount: float
    
    class Config:
        populate_by_name = True
        json_encoders = {ObjectId: str}
    
    @field_validator('id', 'vendor_id', mode='before')
    @classmethod
    def convert_objectid_to_str(cls, v):
        return str(v) if isinstance(v, ObjectId) else v


class ExpenseResponse(BaseModel):
    """Response model for expense data with vendor name."""
    id: str
    year: int
    month: str
    vendor_id: str
    vendor_name: str
    gl_account: str
    amount: float


class VendorSummary(BaseModel):
    """Summary of expenses by vendor."""
    vendor_id: str
    vendor_name: str
    total_amount: float


class MonthSummary(BaseModel):
    """Summary of expenses by month."""
    month: str
    total_amount: float
