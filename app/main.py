from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(title="AI Travel Itinerary Builder")


class TripRequest(BaseModel):
    message: str = Field(min_length=5, max_length=1000)


class TripResponse(BaseModel):
    message: str
    status: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/trips")
def create_trip(request: TripRequest) -> TripResponse:
    return TripResponse(message=request.message, status="received")