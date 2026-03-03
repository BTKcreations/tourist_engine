from typing import List
from core.models import POI, RouteContext
from data.mock_places import RoutingEngine

class StopSelector:
    """
    Module 4: Stop Selection Algorithm
    Uses a Greedy Knapsack heuristic to pick the highest value stops 
    that fit within the remaining time budget.
    """
    
    def select_stops(self, candidates: List[POI], context: RouteContext) -> List[POI]:
        # Calculate heuristic Ratio: Value / Cost
        for poi in candidates:
            _, t_to_poi = RoutingEngine.get_routing_stats(context.start, poi.location)
            _, t_from_poi = RoutingEngine.get_routing_stats(poi.location, context.destination)
            
            # The extra time it takes to visit this POI compared to going straight to B
            detour_time = (t_to_poi + t_from_poi) - context.base_travel_time
            
            # Total cost is the detour + the time spent at the location
            total_time_cost = detour_time + poi.avg_visit_duration
            
            # Ratio = Score / Time
            poi._heuristic_ratio = poi.dynamic_score / max(0.1, total_time_cost)
            poi._marginal_cost = total_time_cost
            
        # Sort by best ratio
        candidates.sort(key=lambda x: getattr(x, '_heuristic_ratio', 0), reverse=True)
        
        selected = []
        time_spent_on_stops = 0.0
        
        # Max extra time allowed over the base direct travel time
        available_extra_time = context.total_time_budget - context.base_travel_time
        
        for poi in candidates:
            if time_spent_on_stops + poi._marginal_cost <= available_extra_time:
                selected.append(poi)
                time_spent_on_stops += poi._marginal_cost
                
                # Hard limit for MVP: Don't overwhelm the sequence with too many short stops
                if len(selected) >= 5:
                    break
                    
        return selected
