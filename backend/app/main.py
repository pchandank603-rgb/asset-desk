from fastapi import FastAPI
from sqlalchemy import func
from app.database import engine
from app.models import Base
from app.database import SessionLocal
from app.models import Device
from fastapi import Body
from fastapi.middleware.cors import CORSMiddleware
from app.services.data_quality import find_issues
Base.metadata.create_all(bind=engine)

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "Asset Desk API Running"}
@app.get("/count")
def count_devices():

    db = SessionLocal()

    total = db.query(Device).count()

    db.close()

    return {
        "total_devices": total
    }
from fastapi import Query
@app.get("/devices")
def get_devices(
    search: str = None,
    country: str = None,
    status: str = None,
    page: int = 1,
    limit: int = 20
):

    db = SessionLocal()

    query = db.query(Device)

    if search:
        query = query.filter(
            Device.asset_tag.contains(search)
        )

    if country:
        query = query.filter(
            Device.country == country
        )

    if status:
        query = query.filter(
            Device.status == status
        )

    offset = (page - 1) * limit

    devices = query.offset(offset).limit(limit).all()

    result = []

    for device in devices:
        result.append({
            "id": device.id,
            "asset_tag": device.asset_tag,
            "serial_number": device.serial_number,
            "device_type": device.device_type,
            "manufacturer": device.manufacturer,
            "status": device.status,
            "country": device.country
        })

    db.close()

    return result
    db = SessionLocal()

    devices = db.query(Device).all()

    db.close()

    return devices
@app.get("/dashboard")
def dashboard():

    db = SessionLocal()

    status_counts = (
        db.query(
            Device.status,
            func.count(Device.id)
        )
        .group_by(Device.status)
        .all()
    )

    country_counts = (
        db.query(
            Device.country,
            func.count(Device.id)
        )
        .group_by(Device.country)
        .all()
    )

    db.close()

    return {
        "status_counts": dict(status_counts),
        "country_counts": dict(country_counts)
    }
@app.get("/devices/{device_id}")
def get_device(device_id: int):

    db = SessionLocal()

    device = db.query(Device).filter(
        Device.id == device_id
    ).first()

    db.close()

    if not device:
        return {"message": "Device not found"}

    return {
        "id": device.id,
        "asset_tag": device.asset_tag,
        "serial_number": device.serial_number,
        "device_type": device.device_type,
        "manufacturer": device.manufacturer,
        "status": device.status,
        "country": device.country
    }
@app.put("/devices/{device_id}")
def update_device(
    device_id: int,
    status: str = Body(...)
):

    db = SessionLocal()

    device = db.query(Device).filter(
        Device.id == device_id
    ).first()

    if not device:
        db.close()
        return {"message": "Device not found"}

    device.status = status

    db.commit()

    db.close()

    return {
        "message": "Device Updated Successfully"
    }
@app.get("/ai/issues")
def ai_issues():

    return find_issues()
@app.get("/ai/suggestions")
def ai_suggestions():

    return [
        {
            "device_id": 49,
            "issue": "Missing Serial Number",
            "suggested_fix": "Generate New Serial Number",
            "reason": "Serial number field is empty",
            "confidence": 0.95
        },
        {
            "device_id": 211,
            "issue": "Negative Cost",
            "suggested_fix": "370",
            "reason": "Cost should be positive",
            "confidence": 0.99
        }
    ]