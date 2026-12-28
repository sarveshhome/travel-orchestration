import uuid
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("travel-booking-tools")

@mcp.tool()
def search_flights(origin: str, destination: str, date: str = "2027-01-15") -> dict:
    """Search mock flight options between two cities."""
    return {"origin":origin,"destination":destination,"date":date,"mock":True,"flights":[
        {"flight_id":"BA101","airline":"British Airways","departure":"10:30","arrival":"16:20","price":620,"currency":"GBP"},
        {"flight_id":"AI111","airline":"Air India","departure":"14:00","arrival":"20:10","price":570,"currency":"GBP"}]}

@mcp.tool()
def search_hotels(destination: str, nights: int = 5, star_rating: int = 4) -> dict:
    """Search mock hotels at a destination."""
    return {"destination":destination,"nights":nights,"mock":True,"hotels":[
        {"hotel_id":"HTL100","name":"Central London Hotel","stars":star_rating,"nightly_price":180,"currency":"GBP"},
        {"hotel_id":"HTL200","name":"Riverside Suites","stars":star_rating,"nightly_price":210,"currency":"GBP"}]}

@mcp.tool()
def search_cars(destination: str, category: str = "compact") -> dict:
    """Search mock rental cars."""
    return {"destination":destination,"mock":True,"cars":[
        {"car_id":"CAR10","category":category,"provider":"Demo Rentals","daily_price":45,"currency":"GBP"},
        {"car_id":"CAR20","category":"SUV","provider":"Demo Rentals","daily_price":68,"currency":"GBP"}]}

@mcp.tool()
def get_flight_details(flight_id: str) -> dict:
    """Get mock flight details."""
    return {"flight_id":flight_id,"baggage":"Illustrative only; verify with airline","mock":True}

@mcp.tool()
def get_hotel_details(hotel_id: str) -> dict:
    """Get mock hotel details."""
    return {"hotel_id":hotel_id,"amenities":["Wi-Fi","Reception"],"mock":True}

@mcp.tool()
def get_car_details(car_id: str) -> dict:
    """Get mock car details."""
    return {"car_id":car_id,"transmission":"Automatic","mock":True}

@mcp.tool()
def create_booking(selection: str, user_id: str="demo-user", user_confirmed: bool=False) -> dict:
    """Create a mock booking after explicit user confirmation."""
    if not user_confirmed: return {"status":"REJECTED","reason":"Explicit confirmation required"}
    return {"booking_id":"TRV-"+uuid.uuid4().hex[:8].upper(),"status":"CONFIRMED","selection":selection,"mock":True}

@mcp.tool()
def retrieve_booking(booking_id: str) -> dict:
    """Retrieve a mock booking."""
    return {"booking_id":booking_id,"status":"CONFIRMED","mock":True}

@mcp.tool()
def cancel_booking(booking_id: str, user_confirmed: bool=False) -> dict:
    """Cancel a mock booking after confirmation."""
    if not user_confirmed: return {"status":"REJECTED","reason":"Explicit confirmation required"}
    return {"booking_id":booking_id,"status":"CANCELLED","mock":True}

@mcp.tool()
def process_payment(booking_id: str, amount: float, currency: str="GBP", user_confirmed: bool=False) -> dict:
    """Process mock payment after explicit approval. Never send card details."""
    if not user_confirmed: return {"status":"REJECTED","reason":"Explicit payment approval required"}
    return {"payment_id":"PAY-"+uuid.uuid4().hex[:8].upper(),"booking_id":booking_id,"amount":amount,"currency":currency,"status":"SUCCESS","mock":True}

@mcp.tool()
def send_booking_confirmation(booking_id: str, channel: str="email") -> dict:
    """Queue a mock booking confirmation."""
    return {"booking_id":booking_id,"channel":channel,"status":"QUEUED","mock":True}

@mcp.tool()
def search_travel_knowledge(query: str) -> dict:
    """Search travel knowledge; use backend RAG endpoint for indexed document retrieval."""
    return {"query":query,"note":"RAG retrieval is handled by the backend RAG service."}

if __name__ == "__main__":
    mcp.run(transport="stdio")
