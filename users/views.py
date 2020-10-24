from django.shortcuts import render
from django.contrib.auth import login, logout, authenticate
from django.http import HttpResponseRedirect, Http404, HttpResponse
from django.shortcuts import reverse

from .forms import CreateUserForm

def logout_view(request):
    """Log the user out."""
    logout(request)

    return HttpResponseRedirect(reverse('analyzer:index'))


def register(request):
    """Register a new user."""
    if request.method != 'POST':
        # Display a blank registration form.
        form = CreateUserForm()
    else:
        # Process completed form.
        form = CreateUserForm(data=request.POST)

        if form.is_valid():
            new_user = form.save()
            # Log the user in and then redirect to the home page.
            authenticated_user = authenticate(email=new_user.email,
                                              password=
                                              request.POST['password1'])
            login(request, authenticated_user)

            return HttpResponseRedirect(reverse('analyzer:index'))

    context = {'form': form}
    return render(request, 'users/register.html', context)