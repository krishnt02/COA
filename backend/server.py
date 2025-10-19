from fastapi import FastAPI, APIRouter, HTTPException
from dotenv import load_dotenv
from starlette.middleware.cors import CORSMiddleware
from motor.motor_asyncio import AsyncIOMotorClient
import os
import logging
from pathlib import Path
from pydantic import BaseModel, Field, ConfigDict
from typing import List, Optional
import uuid
from datetime import datetime, timezone

# Import multiplier and AI explanation utilities
from utils.multiplier import multiply, ai_dot_product
from utils.ai_explainer import generate_explanation


ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

# MongoDB connection
mongo_url = os.environ['MONGO_URL']
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ['DB_NAME']]

# Create the main app without a prefix
app = FastAPI()

# Create a router with the /api prefix
api_router = APIRouter(prefix="/api")


# Define Models
class StatusCheck(BaseModel):
    model_config = ConfigDict(extra="ignore")  # Ignore MongoDB's _id field
    
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    client_name: str
    timestamp: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class StatusCheckCreate(BaseModel):
    client_name: str

# Add your routes to the router instead of directly to app
@api_router.get("/")
async def root():
    return {"message": "Hello World"}

@api_router.post("/status", response_model=StatusCheck)
async def create_status_check(input: StatusCheckCreate):
    status_dict = input.model_dump()
    status_obj = StatusCheck(**status_dict)
    
    # Convert to dict and serialize datetime to ISO string for MongoDB
    doc = status_obj.model_dump()
    doc['timestamp'] = doc['timestamp'].isoformat()
    
    _ = await db.status_checks.insert_one(doc)
    return status_obj

@api_router.get("/status", response_model=List[StatusCheck])
async def get_status_checks():
    # Exclude MongoDB's _id field from the query results
    status_checks = await db.status_checks.find({}, {"_id": 0}).to_list(1000)
    
    # Convert ISO string timestamps back to datetime objects
    for check in status_checks:
        if isinstance(check['timestamp'], str):
            check['timestamp'] = datetime.fromisoformat(check['timestamp'])
    
    return status_checks

# Signed Multiplier API Models
class MultiplyRequest(BaseModel):
    num1: int
    num2: int
    algorithm: str = "standard"  # "standard" or "booths"
    bits: int = 8

class DotProductRequest(BaseModel):
    weights: List[int]
    inputs: List[int]
    bits: int = 8

class ExplainRequest(BaseModel):
    operation_type: str  # "multiply", "dot_product", "step", "algorithm"
    data: dict

# Signed Multiplier API Endpoints
@api_router.post("/multiply")
async def multiply_numbers(request: MultiplyRequest):
    """Perform signed multiplication with step-by-step visualization."""
    try:
        # Validate inputs
        max_val = (1 << (request.bits - 1)) - 1
        min_val = -(1 << (request.bits - 1))
        
        if not (min_val <= request.num1 <= max_val):
            raise HTTPException(
                status_code=400,
                detail=f"num1 must be between {min_val} and {max_val} for {request.bits}-bit representation"
            )
        if not (min_val <= request.num2 <= max_val):
            raise HTTPException(
                status_code=400,
                detail=f"num2 must be between {min_val} and {max_val} for {request.bits}-bit representation"
            )
        
        # Perform multiplication
        result = multiply(
            request.num1,
            request.num2,
            algorithm=request.algorithm,
            bits=request.bits
        )
        
        return result
        
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        logger.error(f"Error in multiply endpoint: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")

@api_router.post("/ai-dot-product")
async def calculate_dot_product(request: DotProductRequest):
    """Calculate dot product using signed multiplication (AI simulation)."""
    try:
        if len(request.weights) != len(request.inputs):
            raise HTTPException(
                status_code=400,
                detail="Weights and inputs must have the same length"
            )
        
        if len(request.weights) == 0:
            raise HTTPException(
                status_code=400,
                detail="Weights and inputs cannot be empty"
            )
        
        # Validate values
        max_val = (1 << (request.bits - 1)) - 1
        min_val = -(1 << (request.bits - 1))
        
        for i, val in enumerate(request.weights):
            if not (min_val <= val <= max_val):
                raise HTTPException(
                    status_code=400,
                    detail=f"weight[{i}] must be between {min_val} and {max_val}"
                )
        
        for i, val in enumerate(request.inputs):
            if not (min_val <= val <= max_val):
                raise HTTPException(
                    status_code=400,
                    detail=f"input[{i}] must be between {min_val} and {max_val}"
                )
        
        # Calculate dot product
        result = ai_dot_product(
            request.weights,
            request.inputs,
            bits=request.bits
        )
        
        return result
        
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        logger.error(f"Error in dot product endpoint: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")

@api_router.post("/explain")
async def explain_operation(request: ExplainRequest):
    """Generate AI-style explanation for an operation."""
    try:
        explanation = generate_explanation(
            request.operation_type,
            request.data
        )
        
        return {
            "explanation": explanation,
            "operation_type": request.operation_type
        }
        
    except Exception as e:
        logger.error(f"Error in explain endpoint: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")

# Include the router in the main app
app.include_router(api_router)

app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origins=os.environ.get('CORS_ORIGINS', '*').split(','),
    allow_methods=["*"],
    allow_headers=["*"],
)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

@app.on_event("shutdown")
async def shutdown_db_client():
    client.close()