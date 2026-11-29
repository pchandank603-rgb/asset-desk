from app.database import SessionLocal
from app.models import Device


def find_issues():

    db = SessionLocal()

    issues = []

    devices = db.query(Device).all()

    seen_serials = {}

    for d in devices:

        # Missing serial number
        if not d.serial_number or d.serial_number == "nan":
            issues.append({
                "device_id": d.id,
                "issue": "Missing Serial Number"
            })

        # Negative cost
        if d.cost is not None and d.cost < 0:
            issues.append({
                "device_id": d.id,
                "issue": "Negative Cost"
            })

        # Duplicate serial number
        if d.serial_number:

            if d.serial_number in seen_serials:

                issues.append({
                    "device_id": d.id,
                    "issue": "Duplicate Serial Number"
                })

            else:
                seen_serials[d.serial_number] = True

    db.close()

    return issues