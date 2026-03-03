from typing import List, Tuple
from core.models import POI, RouteContext, UserPreferences
from engine.module1_corridor import CorridorExtractor
from engine.module2_scoring import ScoringEngine
from engine.module3_feasibility import FeasibilityFilter
from engine.module4_selection import StopSelector
from engine.module5_sequencing import StopSequencer
from engine.module6_recommendation import TimeRecommendationEngine

class TouristOptimizationEngine:
    def __init__(self):
        self.extractor = CorridorExtractor()
        self.scorer = ScoringEngine()
        self.filter = FeasibilityFilter()
        self.selector = StopSelector()
        self.sequencer = StopSequencer()
        self.recommender = TimeRecommendationEngine()
        
    def generate_itinerary(self, context: RouteContext, preferences: UserPreferences) -> Tuple[List[POI], float]:
        """
        Main Pipeline Orchestrating Modules 1-6.
        Returns the optimized sequence of POIs and the total time consumed.
        """
        # Module 1: Corridor POI extraction
        candidates = self.extractor.extract_candidates(context)
        
        # Module 2: Score calculation (Base)
        scored_candidates = self.scorer.calculate_scores(candidates, preferences)
        
        # Module 3: Time validation pass (Hard constraints)
        feasible = self.filter.filter_candidates(scored_candidates, context)
        
        # Module 4: Greedy Selection (Knapsack)
        selected = self.selector.select_stops(feasible, context)
        
        # Module 5: Nearest-neighbor Ordering
        sequence = self.sequencer.sequence_stops(selected, context)
        
        # Module 6: Best Time Evaluation (Score adjustments based on arrival)
        final_sequence = self.recommender.evaluate_timing(sequence)
        
        # Feature 4: Real-Time Recalculation fallback validation
        # Ensuring the generated nearest neighbor path didn't slightly exceed budget
        final_time = self._calculate_total_time(final_sequence, context)
        
        while final_time > context.total_time_budget and final_sequence:
            # Drop the POI with the lowest dynamic score
            final_sequence.sort(key=lambda x: x.dynamic_score)
            final_sequence.pop(0)
            
            # Re-optimizer remaining
            final_sequence = self.sequencer.sequence_stops(final_sequence, context)
            final_sequence = self.recommender.evaluate_timing(final_sequence)
            final_time = self._calculate_total_time(final_sequence, context)

        return final_sequence, final_time
        
    def _calculate_total_time(self, sequence: List[POI], context: RouteContext) -> float:
        from data.mock_places import RoutingEngine
        if not sequence:
            return context.base_travel_time
            
        current = context.start
        time_spent = 0.0
        
        for poi in sequence:
            _, travel = RoutingEngine.get_routing_stats(current, poi.location)
            time_spent += travel
            # Add waiting time if arrived early
            arrival = context.start_time + time_spent
            if arrival < poi.open_time:
                time_spent += (poi.open_time - arrival)
                
            time_spent += poi.avg_visit_duration
            current = poi.location
            
        _, final_leg = RoutingEngine.get_routing_stats(current, context.destination)
        time_spent += final_leg
        return time_spent
