# main/views.py

from django.shortcuts import render, redirect
from .agents import PlaceRecommendationAgent

def home(request):
    return render(request, 'main/index.html')

def results(request):
    if request.method == "POST":
        query = request.POST.get("query", "")
        agent = PlaceRecommendationAgent()
        recommendations = agent.process_query(query)
    
        print("DEBUG: Recommendations:", recommendations)
        
        context = {
            "query": query,
            "results": recommendations,
        }
        return render(request, "main/results.html", context)
    else:
        return redirect("/")

def about(request):
    return render(request, 'main/about.html')

def privacy_policy(request):
    return render(request, 'main/privacy-policy.html')