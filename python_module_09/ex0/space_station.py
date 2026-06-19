#! usr/bin/env python3
try:
    from pydantic import BaseModel, Field, ValidationError
    from datetime import datetime
    from typing import Optional
except ImportError as e:
    print(f"Error importing modules: {e}")
    print("Please ensure you have the 'pydantic' library installed.")
    print("You can install it using pip:")
    print("pip install pydantic")
    exit(1)


class SpaceStation(BaseModel):
    station_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=1, max_length=50)
    crew_size: int = Field(ge=1, le=20)
    power_level: float = Field(ge=0.0, le=100.0)
    oxygen_level: float = Field(ge=0.0, le=100.0)
    last_maintenance: datetime
    is_operational: bool = Field(default=True)
    notes: Optional[str] = Field(default=None, max_length=200)


def station_status(station: SpaceStation) -> None:
    print("Space Station Data Validation ")
    print("==========================================")
    print("Valid station created:")
    print(f"ID: {station.station_id}")
    print(f"Name: {station.name}")
    print(f"Crew: {station.crew_size} people")
    print(f"Power: {station.power_level}%")
    print(f"Oxygen: {station.oxygen_level}%")
    if station.is_operational:
        print("Status: Operational")
    else:
        print("Status: Non-Operational")
    print()
    print("==========================================")


def main():
    station = SpaceStation(
        station_id="ISS001",
        name="International Space Station",
        crew_size=6,
        power_level=85.5,
        oxygen_level=92.3,
        last_maintenance=datetime.now(),
        is_operational=True,
        notes="All systems nominal."
    )
    station_status(station)
    try:
        station = SpaceStation(
            station_id="ISS002",
            name="International Space Station",
            crew_size=25,
            power_level=18.0,
            oxygen_level=95.0,
            last_maintenance=datetime.now(),
            is_operational=True,
            notes="This station has too many"
        )
    except ValidationError as e:
        print("Expected validation error:")
        for error in e.errors():
            print(error["msg"])


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"Error occurred: {e}")
