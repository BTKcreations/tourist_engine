import time
from core.models import Point, RouteContext, UserPreferences
from engine.optimizer import TouristOptimizationEngine
from data.mock_places import TourData, RoutingEngine

def run_test():
    # Defining a realistic journey via our mock graph (San Francisco to Los Angeles)
    start = TourData.START_SF
    dest = TourData.DEST_LA
    
    # Base travel time calculating dynamically over the mocked road-network simulation
    distance_km, base_travel_time = RoutingEngine.get_routing_stats(start, dest)
    
    # Total available time is baseline + ~6 hours for stopping.
    total_budget = base_travel_time + 6.0
    
    context = RouteContext(
        start=start,
        destination=dest,
        start_time=8.0, # 8:00 AM departure
        base_travel_time=base_travel_time,
        total_time_budget=total_budget 
    )
    
    # User prefers Scenic stops and Food
    prefs = UserPreferences(
        max_total_time=total_budget,
        experience_mode="Fastest Scenic",
        corridor_radius=20.0
    )
    
    engine = TouristOptimizationEngine()
    
    print("Initializing Tourist Optimization Engine...\n")
    start_time_meas = time.time()
    
    itinerary, final_time = engine.generate_itinerary(context, prefs)
    
    elapsed = time.time() - start_time_meas
    
    print(f"Algorithm Execution Time: {elapsed:.4f} seconds (Target < 2s)")
    print(f"A -> B Direct Road Distance: {distance_km} km")
    print(f"Base Direct Driving Time: {context.base_travel_time}h")
    print(f"Total Time Budget Allowed: {context.total_time_budget}h")
    print(f"Final Total Itinerary Time: {final_time:.2f}h")
    print("Constraint Check: OK!\n" if final_time <= context.total_time_budget else "Constraint Check: FAILED!\n")
    
    print("=== Suggested Route Sequence ===")
    if not itinerary:
        print("No feasible stops found within the time limits.")
    
    total_score = 0.0
    for i, poi in enumerate(itinerary):
        arr_time = format_hours(poi.arrival_time)
        print(f"{i+1}. [{poi.category}] {poi.name}")
        print(f"    Arrival: {arr_time} | Stay: {poi.avg_visit_duration}h | Rating: {poi.rating}/5.0")
        print(f"    Base Score: {poi.base_score:.2f} -> Adjusted Ex. Score: {poi.dynamic_score:.2f}")
        total_score += poi.dynamic_score
        
    print(f"\n=====================================")
    print(f"Total Experience Score Maxed: {total_score:.2f}")
    
def format_hours(decimal_hours: float) -> str:
    # Converts 9.5 to "09:30"
    hr = int(decimal_hours) % 24
    mins = int((decimal_hours - int(decimal_hours)) * 60)
    return f"{hr:02d}:{mins:02d}"

if __name__ == "__main__":
    run_test()
