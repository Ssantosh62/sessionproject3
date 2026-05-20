from django.shortcuts import render

# Home Page
def home_view(request):
    return render(request, 'testapp/home.html')


# Age Page
def age_view(request):
    print(request.COOKIES)

    name = request.GET.get('name')

    response = render(request, 'testapp/age.html', {'name': name})
    response.set_cookie('name', name)

    return response


# GF Page
def gf_view(request):
    print(request.COOKIES)

    name = request.COOKIES.get('name')
    age = request.GET.get('age')

    response = render(request, 'testapp/gf.html', {'name': name})
    response.set_cookie('age', age)

    return response


# Result Page
def result_view(request):
    print(request.COOKIES)

    name = request.COOKIES.get('name')
    age = request.COOKIES.get('age')
    gfname = request.GET.get('gf')


    return render(
        request,
        'testapp/results.html',
        {
            'name': name,
            'age': age,
            'gf': gfname
        }
    )