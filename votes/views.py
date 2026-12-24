
from django.shortcuts import get_object_or_404, redirect, render
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from scenarios.models import Scenario
from .models import Vote

@login_required
def voting_history(request):
    votes = Vote.objects.filter(
        user=request.user
    ).select_related('scenario').order_by('-created_at')

    return render(
        request,
        'votes/voting_history.html',
        {'votes': votes}
    )

@login_required
def cast_vote(request, scenario_id):
    if request.method == 'POST':
        scenario = get_object_or_404(Scenario, id=scenario_id)

        choice = request.POST.get('choice')

        if not choice:
            messages.error(request, "Please select an option.")
            return redirect('scenario_detail', scenario_id=scenario.id)

        Vote.objects.update_or_create(
            scenario=scenario,
            user=request.user,
            defaults={'choice': choice}
        )

        messages.success(request, "Your vote has been submitted!")

        return redirect('scenario_detail', scenario_id=scenario.id)

    return redirect('scenario_list')

