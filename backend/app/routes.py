import asyncio
import time
from typing import List, Optional
from fastapi import APIRouter, Query, BackgroundTasks
from bson import ObjectId
from app.database import get_spend_collection, get_vendor_collection
from app.schemas import ExpenseResponse, VendorSummary, MonthSummary, ExpenseModel, VendorModel

router = APIRouter()


async def get_vendor_map():
    """Get a mapping of vendor_id to vendor_name."""
    vendor_collection = get_vendor_collection()
    cursor = vendor_collection.find({})
    vendors_raw = await cursor.to_list(length=None)
    vendors = [VendorModel(**vendor) for vendor in vendors_raw]
    return {vendor.id: vendor.name for vendor in vendors}


@router.get("/expenses", response_model=List[ExpenseResponse])
async def get_expenses(
    vendor_id: Optional[List[str]] = Query(None),
    gl_account: Optional[List[str]] = Query(None)
):
    """
    Get all expenses with optional filters for vendor and GL account.
    Supports multiple values for each filter.
    """
    print(f"Received filters - vendor_id: {vendor_id}, gl_account: {gl_account}")
    
    spend_collection = get_spend_collection()
    
    # Build query filter
    query = {}
    if vendor_id:
        # Convert string IDs to ObjectId
        query["vendor_id"] = {"$in": [ObjectId(vid) for vid in vendor_id]}
    if gl_account:
        query["gl_account"] = {"$in": gl_account}
    
    print(f"MongoDB query: {query}")
    
    # Fetch data from MongoDB
    cursor = spend_collection.find(query)
    expenses_raw = await cursor.to_list(length=None)
    
    print(f"Found {len(expenses_raw)} expenses")
    
    # Convert to ExpenseModel objects
    expenses = [ExpenseModel(**expense) for expense in expenses_raw]
    
    # Get vendor names
    vendor_map = await get_vendor_map()
    
    # Convert to response model
    result = []
    for expense in expenses:
        result.append(ExpenseResponse(
            id=expense.id,
            year=expense.year,
            month=expense.month,
            vendor_id=expense.vendor_id,
            vendor_name=vendor_map.get(expense.vendor_id, "Unknown"),
            gl_account=expense.gl_account,
            amount=expense.amount
        ))
    
    return result


@router.get("/expenses/by-vendor", response_model=List[VendorSummary])
async def get_expenses_by_vendor(
    vendor_id: Optional[List[str]] = Query(None),
    gl_account: Optional[List[str]] = Query(None)
):
    """
    Get total expenses grouped by vendor.
    Supports filtering by vendor and GL account.
    """
    spend_collection = get_spend_collection()
    
    # Build match stage for filters
    match_stage = {}
    if vendor_id:
        match_stage["vendor_id"] = {"$in": [ObjectId(vid) for vid in vendor_id]}
    if gl_account:
        match_stage["gl_account"] = {"$in": gl_account}
    
    # Aggregation pipeline
    pipeline = []
    if match_stage:
        pipeline.append({"$match": match_stage})
    
    pipeline.extend([
        {
            "$group": {
                "_id": "$vendor_id",
                "total_amount": {"$sum": "$amount"}
            }
        },
        {
            "$project": {
                "vendor_id": "$_id",
                "total_amount": 1,
                "_id": 0
            }
        },
        {"$sort": {"total_amount": -1}}
    ])
    
    cursor = spend_collection.aggregate(pipeline)
    results = await cursor.to_list(length=None)
    
    # Get vendor names
    vendor_map = await get_vendor_map()
    
    # Add vendor names to results
    for result in results:
        vendor_id_str = str(result["vendor_id"])
        result["vendor_id"] = vendor_id_str
        result["vendor_name"] = vendor_map.get(vendor_id_str, "Unknown")
    
    return [VendorSummary(**result) for result in results]


@router.get("/expenses/by-month", response_model=List[MonthSummary])
async def get_expenses_by_month(
    vendor_id: Optional[List[str]] = Query(None),
    gl_account: Optional[List[str]] = Query(None)
):
    """
    Get total expenses grouped by month.
    Supports filtering by vendor and GL account.
    """
    spend_collection = get_spend_collection()
    
    # Build match stage for filters
    match_stage = {}
    if vendor_id:
        match_stage["vendor_id"] = {"$in": [ObjectId(vid) for vid in vendor_id]}
    if gl_account:
        match_stage["gl_account"] = {"$in": gl_account}
    
    # Aggregation pipeline
    pipeline = []
    if match_stage:
        pipeline.append({"$match": match_stage})
    
    # Month order for sorting
    month_order = [
        "January", "February", "March", "April", "May", "June",
        "July", "August", "September", "October", "November", "December"
    ]
    
    pipeline.extend([
        {
            "$group": {
                "_id": "$month",
                "total_amount": {"$sum": "$amount"}
            }
        },
        {
            "$project": {
                "month": "$_id",
                "total_amount": 1,
                "_id": 0
            }
        }
    ])
    
    cursor = spend_collection.aggregate(pipeline)
    results = await cursor.to_list(length=None)
    
    # Sort by month order
    sorted_results = sorted(
        results,
        key=lambda x: month_order.index(x["month"]) if x["month"] in month_order else 999
    )
    
    return [MonthSummary(**result) for result in sorted_results]


@router.get("/vendors")
async def get_vendors():
    """Get all vendors."""
    vendor_collection = get_vendor_collection()
    cursor = vendor_collection.find({})
    vendors = await cursor.to_list(length=None)
    return [{"id": str(v["_id"]), "name": v["name"]} for v in vendors]


@router.get("/gl-accounts")
async def get_gl_accounts():
    """Get all unique GL accounts."""
    spend_collection = get_spend_collection()
    gl_accounts = await spend_collection.distinct("gl_account")
    return sorted(gl_accounts)


@router.post("/long-task")
async def trigger_long_task(background_tasks: BackgroundTasks):
    """
    Simulate a long-running task that takes 15 minutes.
    This runs in the background without blocking other requests.
    """
    def background_task():
        # Simulate long-running task (15 minutes = 900 seconds)
        time.sleep(900)
    
    # Add the task to background tasks
    background_tasks.add_task(background_task)
    
    return {"message": "Long-running task started"}
