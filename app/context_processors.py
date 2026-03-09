from .models import Leave
def leave_requests(request):
    pending_requests = Leave.objects.filter(status = "Pending") 
    return {'requests': pending_requests,}

