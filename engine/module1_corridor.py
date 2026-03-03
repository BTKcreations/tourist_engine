import random
from typing import List
from core.models import Point, POI, RouteContext
from data.mock_places import TourData

class CorridorExtractor:
    """
    Module 1: Route Corridor Extraction
    Returns the real mock places dataset.
    """
    
    def __init__(self):
        self.categories = ["Food", "Nature", "Heritage", "Scenic", "Rest Stop"]

    def extract_candidates(self, context: RouteContext) -> List[POI]:
        """
        Returns the mock realistic Dataset for California Coast.
        In a real application, this would filter by radius from RouteContext.
        """
        # Shallow copy to ensure algorithms can manipulate instance flags safely
        import copy
        return copy.deepcopy(TourData.MOCK_POIS)
