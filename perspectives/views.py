
from django.shortcuts import get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from scenarios.models import Scenario
from responses.models import Response

@login_required
def add_perspective(request, scenario_id):

    scenario = get_object_or_404(Scenario, id=scenario_id)

    if request.method == 'POST':

        choice = request.POST.get('choice')
        reasoning = request.POST.get('reasoning')

        if choice and reasoning:
            Response.objects.create(
                scenario=scenario,
                user=request.user,
                choice=choice,
                reasoning=reasoning
            )

            messages.success(
                request,
                "Your perspective has been shared successfully!"
            )

        else:
            messages.error(
                request,
                "Please fill in both fields."
            )

    return redirect('scenario_detail', scenario_id=scenario.id)
