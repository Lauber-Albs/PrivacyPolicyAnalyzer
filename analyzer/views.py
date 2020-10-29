from django.shortcuts import render
from django.http import HttpResponseRedirect
from django.shortcuts import reverse
from django.contrib.admin.views.decorators import user_passes_test, staff_member_required

from .models import Feedback
from .forms import SubmitForm, FeedbackForm
from .analyzer import Analyzer

def index(request):
    """The main page where the analysis takes place."""
    if request.method != 'POST':
        submit_form = SubmitForm()
        feedback_form = FeedbackForm()
    else:
        # POST data submitted; process data.
        if request.POST.get('submit_policy', False):
            submit_form = SubmitForm(data=request.POST)
            if submit_form.is_valid():
                # Analyze and parse the policy and find interesting sections.
                analyzer = Analyzer(submit_form.cleaned_data['policy'])
                analyzer.find_interesting_sections()
                critical_sections, worrying_sections, other_sections = analyzer.organize_sections()
                
                if critical_sections or worrying_sections or other_sections:
                    # Render the results.
                    context = {'critical_sections': critical_sections,
                        'worrying_sections': worrying_sections,
                        'other_sections': other_sections,
                        'len_sections': len(critical_sections) + len(worrying_sections) + len(other_sections)}
                    
                    return render(request, 'analyzer/result.html', context)
                else:
                    # Redirect to failed page.
                    return HttpResponseRedirect(reverse('analyzer:result_failed'))
        elif request.POST.get('submit_feedback', False):
            feedback_form = FeedbackForm(data=request.POST)
            if feedback_form.is_valid():
                #feedback_form.save()
                # TODO: SAVE THE FEEDBACK FORM AND MAKE A GUI FOR THE ADMINS TO SEE.

                return HttpResponseRedirect(reverse('analyzer:index'))
    
    context = {'policy_form': submit_form, 'feedback_form': feedback_form}
    return render(request, 'analyzer/index.html', context)


@staff_member_required
def display_feedback(request):
    """Display all feedback from users."""
    all_feedback = Feedback.objects.all().order_by('date_submitted')

    return render(request, 'analyzer/display_feedback.html')

def result(request):
    """The result of the analysis."""
    return render(request, 'analyzer/result.html')


def result_failed(request):
    """The page when the analyzer failed to parse the Privacy Policy."""
    return render(request, 'analyzer/result_failed.html')