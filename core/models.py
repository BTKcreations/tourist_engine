from dataclasses import dataclass, field
from typing import List, Optional, Dict

@dataclass
class Point:
    """Represents a geographic coordinate."""
    lat: float
    lng: float

@dataclass
class POI:
    """Represents a Point of Interest (Candidate Stop) along the corridor."""
    id: str
    name: str
    location: Point
    category: str
    rating: float
    review_count: int
    popularity_index: float  # Normalized 0.0 to 1.0
    open_time: float         # 24-hour float format (e.g., 9.0 for 9 AM)
    close_time: float        # 24-hour float format (e.g., 17.5 for 5:30 PM)
    avg_visit_duration: float # In hours
    
    # Computed values
    base_score: float = 0.0
    dynamic_score: float = 0.0
    arrival_time: float = -1.0  # Estimated arrival time in 24h format

@dataclass
class UserPreferences:
    """Represents the custom preferences for the trip."""
    max_total_time: float     # Total maximum time for the journey from A to B (in hours)
    experience_mode: str = "Balanced"  # Fastest Scenic, Nature Heavy, Food Trail, Heritage Route, Balanced
    corridor_radius: float = 15.0      # Base search radius in km
    
    # Custom category weight multipliers assigned based on mode or user input
    category_weights: Dict[str, float] = field(default_factory=dict)

@dataclass
class RouteContext:
    """Represents the state of the overall trip."""
    start: Point
    destination: Point
    start_time: float         # Departure hour of the day (e.g., 8.5 for 8:30 AM)
    base_travel_time: float   # Direct A -> B travel time with no stops (in hours)
    total_time_budget: float  # Absolute max time (in hours) user is willing to spend
