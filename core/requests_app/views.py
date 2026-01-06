from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import RequestForm
from .models import ODProof
from django.http import HttpResponse
@login_required
def submit_request(request):
    if request.method == 'POST':
        form = RequestForm(request.POST)
        files = request.FILES.getlist('proofs')

        if form.is_valid():
            req = form.save(commit=False)
            req.student = request.user
            req.save()

            for f in files:
                ODProof.objects.create(request=req, file=f)

            return redirect('request_success')

    else:
        form = RequestForm()

    return render(request, 'requests_app/submit_request.html', {'form': form})

def request_success(request):
    return render(request, 'requests_app/success.html')

def submit_request(request):
    return HttpResponse("OD / Leave Request Page Working ✅")
