
from django.shortcuts import render
from django.contrib.auth.decorators import login_required

from .models import Response


@login_required
def my_perspectives(request):
    perspectives = Response.objects.filter(
        user=request.user
    ).select_related('scenario').order_by('-created_at')

    return render(
        request,
        'responses/my_perspectives.html',
        {'perspectives': perspectives}
    )
