from core.models import Point, POI

# --- Mock Geography (California Coast) ---
class TourData:
    START_SF = Point(lat=37.7749, lng=-122.4194)
    DEST_LA = Point(lat=34.0522, lng=-118.2437)
    
    # We define a mocked list of realistic places with their approximate data
    MOCK_POIS = [
        POI(
            id="sc_01", name="Santa Cruz Boardwalk", location=Point(lat=36.9741, lng=-122.0308),
            category="Rest Stop", rating=4.5, review_count=12000, popularity_index=0.9,
            open_time=10.0, close_time=20.0, avg_visit_duration=1.5
        ),
        POI(
            id="mb_01", name="Monterey Bay Aquarium", location=Point(lat=36.6183, lng=-121.9015),
            category="Nature", rating=4.9, review_count=25000, popularity_index=1.0,
            open_time=10.0, close_time=17.0, avg_visit_duration=2.5
        ),
        POI(
            id="bs_01", name="Big Sur Bixby Bridge", location=Point(lat=36.3714, lng=-121.9017),
            category="Scenic", rating=4.8, review_count=8000, popularity_index=0.85,
            open_time=0.0, close_time=24.0, avg_visit_duration=0.5
        ),
        POI(
            id="hc_01", name="Hearst Castle", location=Point(lat=35.6852, lng=-121.1666),
            category="Heritage", rating=4.7, review_count=15000, popularity_index=0.9,
            open_time=9.0, close_time=16.0, avg_visit_duration=2.0
        ),
        POI(
            id="slo_01", name="Downtown SLO Farmers Market", location=Point(lat=35.2828, lng=-120.6596),
            category="Food", rating=4.6, review_count=4000, popularity_index=0.7,
            open_time=18.0, close_time=21.0, avg_visit_duration=1.5
        ),
        POI(
            id="sol_01", name="Solvang Danish Village", location=Point(lat=34.5958, lng=-120.1376),
            category="Heritage", rating=4.4, review_count=9000, popularity_index=0.75,
            open_time=9.0, close_time=18.0, avg_visit_duration=1.5
        ),
        POI(
            id="sb_01", name="Santa Barbara Pier", location=Point(lat=34.4098, lng=-119.6850),
            category="Food", rating=4.5, review_count=11000, popularity_index=0.8,
            open_time=8.0, close_time=22.0, avg_visit_duration=1.0
        ),
        POI(
            id="mal_01", name="Malibu Surfrider Beach", location=Point(lat=34.0360, lng=-118.6781),
            category="Scenic", rating=4.7, review_count=6000, popularity_index=0.85,
            open_time=6.0, close_time=20.0, avg_visit_duration=1.0
        )
    ]

# Mocks a Distance/Routing Graph Matrix (Distance in km, Time in hours)
# Format: (P1_Lat_Lng_Hash, P2_Lat_Lng_Hash) -> (Distance_str, Time_str) -> To avoid hashing issues we use a dynamic routing emulator with a road-factor.

import math

class RoutingEngine:
    """
    To truly model Distance (Routing) instead of Displacement (Haversine),
    we create a simulation of a Road Network graph.
    """
    
    @staticmethod
    def get_routing_stats(p1: Point, p2: Point) -> tuple[float, float]:
        """
        Returns (road_distance_km, road_travel_time_hours)
        """
        # Calculate Haversine Displacement
        R = 6371.0 # Earth radius in km
        lat1, lon1 = math.radians(p1.lat), math.radians(p1.lng)
        lat2, lon2 = math.radians(p2.lat), math.radians(p2.lng)
        
        dlon = lon2 - lon1
        dlat = lat2 - lat1
        a = math.sin(dlat / 2)**2 + math.cos(lat1) * math.cos(lat2) * math.sin(dlon / 2)**2
        c = 2 * math.asin(math.sqrt(a))
        displacement_km = R * c
        
        # In the real world, Road Distance > Displacement. 
        # A common winding factor for coastal/mountain roads is ~1.3 to 1.4
        # For highways, it's ~1.1 to 1.2. We simulate realistic route distances.
        winding_factor = 1.35
        road_distance_km = displacement_km * winding_factor
        
        # Simulate traffic and speed limits.
        # Average highway + local road speed ~ 75 km/h
        avg_speed_kmh = 75.0
        travel_time_hours = road_distance_km / avg_speed_kmh
        
        return round(road_distance_km, 2), round(travel_time_hours, 2)
