from django.shortcuts import render

def application_form(request):

    if request.method == "POST":

        name = request.POST.get("name")
        phone = request.POST.get("phone")
        email = request.POST.get("email")

        # Send data to result page
        context = {
            "name": name,
            "phone": phone,
            "email": email,
        }

        return render(request, "myapp/result.html", context)

    return render(request, "myapp/index.html")
