
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.contrib import messages
from django.db import IntegrityError, transaction

from .forms import (
    CustomUserCreationForm,
    EditProfileForm,
    ProfilePictureForm,
)

from votes.models import Vote
from responses.models import Response


def register(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)

        if form.is_valid():
            try:
                with transaction.atomic():
                    form.save()

                messages.success(
                    request,
                    "Account created successfully! Please login."
                )
                return redirect('login')

            except IntegrityError:
                form.add_error(
                    'username',
                    "This username is already taken. Please choose another one."
                )

    else:
        form = CustomUserCreationForm()

    return render(request, 'registration/register.html', {
        'form': form
    })


@login_required
def dashboard(request):

    votes = Vote.objects.filter(
        user=request.user
    ).select_related('scenario').order_by('-created_at')

    perspectives = Response.objects.filter(
        user=request.user
    ).select_related('scenario').order_by('-created_at')

    return render(request, 'registration/dashboard.html', {
        'votes': votes,
        'perspectives': perspectives,
        'total_votes': votes.count(),
        'total_perspectives': perspectives.count(),
    })


@login_required
def edit_profile(request):

    if request.method == 'POST':
        form = EditProfileForm(
            request.POST,
            instance=request.user
        )

        if form.is_valid():
            form.save()
            messages.success(
                request,
                "Your profile was updated successfully!"
            )
            return redirect('dashboard')

    else:
        form = EditProfileForm(instance=request.user)

    return render(
        request,
        'registration/edit_profile.html',
        {'form': form}
    )


@login_required
def upload_profile_picture(request):

    if request.method == 'POST':
        form = ProfilePictureForm(
            request.POST,
            request.FILES,
            instance=request.user
        )

        if form.is_valid():
            form.save()
            messages.success(
                request,
                "Profile picture updated successfully!"
            )
            return redirect('dashboard')

    else:
        form = ProfilePictureForm(instance=request.user)

    return render(
        request,
        'registration/upload_profile_picture.html',
        {'form': form}
    )
