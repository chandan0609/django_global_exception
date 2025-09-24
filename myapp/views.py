from django.http import JsonResponse 
from django.shortcuts import render

 

def divide_view(request): 
    
    if request.method == 'POST':
        try: 
            dividend = int(request.POST.get('dividend',1))
            divisor = int(request.POST.get('divisor',1))
            result= dividend/divisor
            return JsonResponse({"result": result}) 

        except Exception as e: 
            raise e  # We'll handle it globally
    else:
        return render(request, 'myapp/division_form.html')
    return render(request, 'myapp/division_form.html')