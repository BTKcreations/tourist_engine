import math
from typing import List
from core.models import POI, RouteContext, Point
from data.mock_places import RoutingEngine

class FeasibilityFilter:
    """
    Module 3: Time Feasibility Filter
    Removes POIs that cannot possibly be visited within the total time budget.
    """
    
    def filter_candidates(self, candidates: List[POI], context: RouteContext) -> List[POI]:
        feasible = []
        
        for poi in candidates:
            # 1. Travel Time Check (A -> POI -> B)
            _, t_to_poi = RoutingEngine.get_routing_stats(context.start, poi.location)
            _, t_from_poi = RoutingEngine.get_routing_stats(poi.location, context.destination)
            total_travel_time = t_to_poi + t_from_poi
            
            # Constraint check: Travel Time + Minimum Visit Time <= Total Time Budget
            if total_travel_time + poi.avg_visit_duration > context.total_time_budget:
                continue
                
            # 2. Hard Open/Close Check (Rough estimate)
            arrival_estimate = context.start_time + t_to_poi
            
            # Will the POI be closed when we arrive?
            if arrival_estimate > poi.close_time:
                continue
                
            # If we arrive before it opens, we'd have to wait. Add wait time check.
            wait_time = max(0.0, poi.open_time - arrival_estimate)
            if total_travel_time + wait_time + poi.avg_visit_duration > context.total_time_budget:
                continue
                
            feasible.append(poi)
            
        return feasible
