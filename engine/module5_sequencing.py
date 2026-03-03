from typing import List
from core.models import POI, RouteContext
from data.mock_places import RoutingEngine

class StopSequencer:
    """
    Module 5: Stop Sequencing Engine
    Orders the selected POIs using a Nearest Neighbor Heuristic with Time Windows.
    """
    
    def sequence_stops(self, selected: List[POI], context: RouteContext) -> List[POI]:
        if not selected:
            return []
            
        unvisited = list(selected)
        route_sequence = []
        
        current_loc = context.start
        current_time = context.start_time
        
        while unvisited:
            best_poi = None
            best_cost = float('inf')
            
            for poi in unvisited:
                _, travel_time = RoutingEngine.get_routing_stats(current_loc, poi.location)
                arrival_time = current_time + travel_time
                
                # If we arrive before it opens, we wait.
                # If we arrive after it closes, it's a huge penalty (should be filtered but just in case)
                wait_time = max(0.0, poi.open_time - arrival_time)
                
                penalty = 0.0
                if arrival_time > poi.close_time:
                    penalty = 100.0 # Huge penalty for missing time window
                    
                # Cost function balances pure distance and wait time
                cost = travel_time + wait_time + penalty
                
                if cost < best_cost:
                    best_cost = cost
                    best_poi = poi
                    
            if best_poi:
                # Update state
                _, travel_time = RoutingEngine.get_routing_stats(current_loc, best_poi.location)
                arrival_time = current_time + travel_time
                wait_time = max(0.0, best_poi.open_time - arrival_time)
                
                # Actual hour we begin the visit
                best_poi.arrival_time = round(arrival_time + wait_time, 2)
                
                current_loc = best_poi.location
                current_time = best_poi.arrival_time + best_poi.avg_visit_duration
                
                route_sequence.append(best_poi)
                unvisited.remove(best_poi)
            else:
                break
                
        return route_sequence
