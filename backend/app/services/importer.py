import pandas as pd

from app.database import SessionLocal
from app.models import Device


def import_csv():

    db = SessionLocal()

    df = pd.read_csv("../data/devices_setA.csv")

    for _, row in df.iterrows():

        device = Device(
            asset_tag=str(row["asset_tag"]),
            serial_number=str(row["serial_number"]),
            device_type=str(row["device_type"]),
            manufacturer=str(row["manufacturer"]),
            model=str(row["model"]),
            status=str(row["status"]),
            assigned_to=str(row["assigned_to"]),
            country=str(row["country"]),
            purchase_date=str(row["purchase_date"]),
            warranty_end=str(row["warranty_end"]),
            cost=float(row["cost"]) if pd.notna(row["cost"]) else 0
        )

        db.add(device)

    db.commit()
    db.close()

    print("CSV Imported Successfully")