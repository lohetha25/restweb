from django.shortcuts import render


# Home Page
def home(request):
    return render(request, 'restaurant/home.html')


# Menu Page
def menu(request):
    return render(request, 'restaurant/menu.html')


# Administration Page
def administration(request):
    staff = [
        {
            'name': 'Arun Kumar',
            'role': 'Manager',
            'image': 'restaurant/images/person1.jpg'
        },
        {
            'name': 'Priya Sharma',
            'role': 'Head Chef',
            'image': 'restaurant/images/person2.jpg'
        },
        {
            'name': 'Rahul',
            'role': 'Assistant Chef',
            'image': 'restaurant/images/person3.jpg'
        },
        {
            'name': 'Meena',
            'role': 'Receptionist',
            'image': 'restaurant/images/person4.jpg'
        },
        {
            'name': 'Karthik',
            'role': 'Supervisor',
            'image': 'restaurant/images/person5.jpg'
        },
        {
            'name': 'Divya',
            'role': 'Staff Member',
            'image': 'restaurant/images/person6.jpg'
        }
    ]

    return render(
        request,
        'restaurant/administration.html',
        {'staff': staff}
    )


# Contact Page
def contact(request):
    return render(request, 'restaurant/contact.html')