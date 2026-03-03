import math
from typing import List
from core.models import POI, UserPreferences

class ScoringEngine:
    """
    Module 2: POI Scoring Engine
    Calculates the Base Score and applies experience category weights.
    Time suitability is applied later in the pipeline when sequence arrival times are known.
    """
    
    def __init__(self):
        # Default global category weights if not defined by the user
        self.default_category_weights = {
            "Food": 1.0,
            "Nature": 1.0,
            "Heritage": 1.0,
            "Scenic": 1.0,
            "Rest Stop": 0.8
        }
        
    def calculate_scores(self, candidates: List[POI], preferences: UserPreferences) -> List[POI]:
        """
        Updates the base_score for each candidate POI.
        """
        # Feature 2: Experience Mode
        weights = preferences.category_weights
        if not weights:
            # Map experience modes to active multipliers
            weights = dict(self.default_category_weights)
            if preferences.experience_mode == "Nature Heavy":
                weights["Nature"] = 2.0
                weights["Scenic"] = 1.5
            elif preferences.experience_mode == "Food Trail":
                weights["Food"] = 2.5
            elif preferences.experience_mode == "Heritage Route":
                weights["Heritage"] = 2.5
            elif preferences.experience_mode == "Fastest Scenic":
                weights["Scenic"] = 3.0

        for poi in candidates:
            # Base Score calculation
            # Logarithmic cap on review count mapping loosely to a 0.0 - 1.0 multiplier
            review_factor = math.log10(max(10, poi.review_count)) / 4.0 
            review_factor = min(review_factor, 1.0)
            
            # Out of 5.0 scale:
            # 40% Rating, 40% Popularity, 20% Review Volume
            raw_score = (poi.rating * 0.4) + (poi.popularity_index * 5.0 * 0.4) + (review_factor * 5.0 * 0.2)
            
            # Apply user preference multiplier
            cat_weight = weights.get(poi.category, 1.0)
            
            poi.base_score = round(raw_score * cat_weight, 2)
            poi.dynamic_score = poi.base_score
            
        return candidates
