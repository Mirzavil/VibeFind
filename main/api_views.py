# main/api_views.py

from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from .agents import PlaceRecommendationAgent

@api_view(["POST"])
@permission_classes([AllowAny])  
def recommendation_api(request):
    """
    Accepts a POST request with a 'query' in the request data,
    uses the PlaceRecommendationAgent to process it, and returns recommendations.
    """
    query = request.data.get("query", "")
    if not query:
        return Response({"error": "Query parameter is required."}, status=400)
    
    agent = PlaceRecommendationAgent()
    recommendations, extra_context = agent.process_query(query)
    
    return Response({
        "query": query,
        "recommendations": recommendations,
        "context": extra_context
    })
