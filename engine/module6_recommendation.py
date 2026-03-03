from typing import List
from core.models import POI

class TimeRecommendationEngine:
    """
    Module 6: Best Time Recommendation Engine
    Evaluates how good the scheduled arrival time is for the given POI.
    Modifies the dynamic_score of the POI based on time quality.
    """
    
    def evaluate_timing(self, sequence: List[POI]) -> List[POI]:
        for poi in sequence:
            # Identify ideal timing hour heuristically based on category
            if poi.category == "Scenic":
                ideal_time = 17.5 # Golden hour / Sunset approx
            elif poi.category == "Food":
                # Evaluate closest mealtime
                dist_to_lunch = abs(poi.arrival_time - 12.5)
                dist_to_dinner = abs(poi.arrival_time - 19.5)
                ideal_time = 12.5 if dist_to_lunch < dist_to_dinner else 19.5
            else:
                # Default middle of the operational window
                ideal_time = (poi.open_time + poi.close_time) / 2.0
                
            # Calculate deviation from ideal time
            deviation = abs(poi.arrival_time - ideal_time)
            
            # Simple penalty heuristic: lose up to 25% of dynamic score if poor timing
            max_penalty = 0.25
            penalty = min(max_penalty, deviation * 0.05)
            
            # Time Suitability Multiplier applied
            time_suitability = 1.0 - penalty
            
            poi.dynamic_score = round(poi.base_score * time_suitability, 2)
            
        return sequence
