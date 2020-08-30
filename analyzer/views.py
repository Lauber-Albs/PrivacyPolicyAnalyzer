from django.shortcuts import render
from django.http import HttpResponseRedirect
from django.shortcuts import reverse

from .forms import SubmitForm
from .analyzer import Analyzer

def index(request):
    """The main page where the analysis takes place."""
    if request.method != 'POST':
        form = SubmitForm()
    else:
        # POST data submitted; process data.
        form = SubmitForm(data=request.POST)
        if form.is_valid():
            
            # TODO: ANALYZE THE POLICY AND GET RESULTS HERE
            analyzer = Analyzer(form.cleaned_data['policy'])
            analyzer.find_interesting_sections()

            # Redirect to results page.
            return HttpResponseRedirect(reverse('analyzer:result'))
    
    context = {'form': form}
    return render(request, 'analyzer/index.html', context)


def result(request):
    """The result of the analysis."""
    return render(request, 'analyzer/result.html')
