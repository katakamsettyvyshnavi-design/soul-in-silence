
from django.shortcuts import render, get_object_or_404
from django.db.models import Count
from votes.models import Vote
from responses.models import Response
from .models import Scenario


def scenario_detail(request, scenario_id):
    scenario = get_object_or_404(Scenario, id=scenario_id)

    # Voting results
    results = (
        Vote.objects
        .filter(scenario=scenario)
        .values('choice')
        .annotate(total=Count('id'))
        .order_by('-total')
    )

    total_votes = Vote.objects.filter(scenario=scenario).count()

    for result in results:
        result['percentage'] = round(
            (result['total'] / total_votes) * 100
        ) if total_votes else 0

    # User perspectives
    perspectives = Response.objects.filter(
        scenario=scenario
    ).select_related('user').order_by('-created_at')

    return render(request, 'scenarios/scenario_detail.html', {
        'scenario': scenario,
        'results': results,
        'total_votes': total_votes,
        'perspectives': perspectives,
    })


def scenario_list(request):
    scenarios = Scenario.objects.all().order_by('-id')

    return render(request, 'scenarios/scenario_list.html', {
        'scenarios': scenarios
    })
