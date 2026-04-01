from django.shortcuts import render

# Create your views here.

def index(request):
    context ={
      "para":"""Despre tine" (Romanian for 'About You') is a dance-pop song by the Moldovan band O-Zone,/n
                released in 2002. Written and produced by Dan Balan, it was part of their album DiscO-Zone.
                The song gained international recognition after the success of "Dragostea din tei".
                It topped charts in Romania and Norway and received multiple awards including Best Song
                at the MTV Romania Music Awards. Lorem ipsum dolor sit amet consectetur adipisicing elit. Suscipit
                cupiditate quis a voluptatibus voluptas cumque necessitatibus veritatis modi, odit sequi labore magni
                vitae quaerat odio voluptates doloremque ullam? Nobis aliquid consequuntur impedit possimus nesciunt
                numquam modi amet necessitatibus illo similique quasi consectetur consequatur molestias, mollitia
                accusamus. Cupiditate totam sunt facilis laboriosam tempore accusamus exercitationem, alias quibusdam
                tempora? Et nostrum perferendis asperiores quidem! Placeat animi nihil dolorum tempora quisquam itaque
                iusto adipisci rerum, esse non reiciendis recusandae quos vitae quasi labore quae iste nulla temporibus.
                Nisi ea illo maxime numquam nemo, totam quaerat corporis, quam nostrum impedit dolor ab veritatis odit.
            """,
        "para1":""" Major global events are shaping the world today. From technology advancements
                to international relations, daily updates bring new developments across industries.
                Stay tuned for the latest verified news and updates from around the globe.
                Lorem ipsum dolor sit amet consectetur adipisicing elit. Eligendi minima velit rerum nostrum magnam
                temporibus nobis explicabo dolore doloremque ab, a saepe officiis, deleniti quis?""",

            "para2":""" 'Despre tine' (Romanian for 'About You') is a dance-pop song by the Moldovan band O-Zone,
                released in 2002. Written and produced by Dan Balan, it was part of their album DiscO-Zone.
                The song gained international recognition after the success of "Dragostea din tei".
                It topped charts in Romania and Norway and received multiple awards including Best Song
                at the MTV Romania Music Awards. Lorem ipsum dolor sit amet consectetur adipisicing elit. Suscipit
                cupiditate quis a voluptatibus voluptas cumque necessitatibus veritatis modi, odit sequi labore magni
                vitae quaerat odio voluptates doloremque ullam? Nobis aliquid consequuntur impedit possimus nesciunt
                numquam modi amet necessitatibus illo similique quasi consectetur consequatur molestias, mollitia
                accusamus. Cupiditate totam sunt facilis laboriosam tempore accusamus exercitationem, alias quibusdam
                tempora? Et nostrum perferendis asperiores quidem! Placeat animi nihil dolorum tempora quisquam itaque
                iusto adipisci rerum, esse non reiciendis recusandae quos vitae quasi labore quae iste nulla temporibus.
                Nisi ea illo maxime numquam nemo, totam quaerat corporis, quam nostrum impedit dolor ab veritatis odit.""",

            "para4":"""Major global events are shaping the world today. From technology advancements
                to international relations, daily updates bring new developments across industries.
                Stay tuned for the latest verified news and updates from around the globe.""",


        #    "image1": "https://upload.wikimedia.org/wikipedia/commons/thumb/2/24/1er_Meeting_International_d%27Education_Physique_F%C3%A9minine_de_Sports_Athl%C3%A9tiques_1921.jpg"
   

    }
    return render(request,'index.html',context)


def sample(request):
    context ={
"name":"virat",
"team":"RCB",
  "num": [10, 20, 30, 40],
    "student" : {
    "name": "Abhishek",
    "age": 22,
    "marks": "90"
          }
}
    return render(request,'sample.html',context)


def sum_of_two(request,a,b):
    context ={
        'a':a,
        'b' :b,
        'c':a+b
        
}
    return render(request,'sample1.html',context)

def greater_then(request, n):
    context={'n':n}
    return render(request,'sample4.html',context)

def lower_case(request,n):
    context={
        'n':n
    }
    return render(request,'sample5.html',context)

def even_odd(request,n):
    context={
        'n':n
    }
    return render(request,'sample6.html',context)

def vowel(request,ch):
    context={
        'ch':ch
    }
    return render(request,'sample2.html',context)



def length_of_number(request,num):
    context={
        'num':num
    }
    return render(request,'sample3.html',context)


def leap_year(request,year):
    context={
        'year':year
    }
    return render(request,'sample7.html',context)


def string(request,str):
    context={
        'str':str
    }
    return render(request,'sample8.html',context)

def employee(request):
    emp_data=[

        {'empno': 1001, 'ename': "Aarav Sharma", 'job': 'Developer'},
        {'empno': 1002, 'ename': "Vivaan Reddy", 'job': 'Manager'},
        {'empno': 1003, 'ename': "Aditya Kumar", 'job': 'Tester'},
        {'empno': 1004, 'ename': "Krishna Patel", 'job': 'Clerk'},
        {'empno': 1005, 'ename': "Arjun Singh", 'job': 'HR'},
        {'empno': 1006, 'ename': "Sai Kiran", 'job': 'Developer'},
        {'empno': 1007, 'ename': "Rohit Verma", 'job': 'Manager'},
        {'empno': 1008, 'ename': "Karthik Raj", 'job': 'Tester'},
        {'empno': 1009, 'ename': "Manoj Kumar", 'job': 'Developer'},
        {'empno': 1010, 'ename': "Suresh Babu", 'job': 'Clerk'},
        {'empno': 1011, 'ename': "Nikhil Jain", 'job': 'Developer'},
        {'empno': 1012, 'ename': "Harsha Vardhan", 'job': 'Manager'},
        {'empno': 1013, 'ename': "Chandan Das", 'job': 'Tester'},
        {'empno': 1014, 'ename': "Praveen Kumar", 'job': 'Developer'},
        {'empno': 1015, 'ename': "Ramesh Gowda", 'job': 'Clerk'},
        {'empno': 1016, 'ename': "Deepak Yadav", 'job': 'HR'},
        {'empno': 1017, 'ename': "Vikas Gupta", 'job': 'Developer'},
        {'empno': 1018, 'ename': "Anil Mehta", 'job': 'Manager'},
        {'empno': 1019, 'ename': "Rahul Nair", 'job': 'Tester'},
        {'empno': 1020, 'ename': "Ajay Sharma", 'job': 'Developer'},
        {'empno': 1021, 'ename': "Sunil Patil", 'job': 'Clerk'},
        {'empno': 1022, 'ename': "Kiran Rao", 'job': 'Developer'},
        {'empno': 1023, 'ename': "Varun Shetty", 'job': 'Tester'},
        {'empno': 1024, 'ename': "Mahesh Bhat", 'job': 'Manager'},
        {'empno': 1025, 'ename': "Ganesh Naik", 'job': 'Developer'},
        {'empno': 1026, 'ename': "Shiva Prasad", 'job': 'HR'},
        {'empno': 1027, 'ename': "Ravi Teja", 'job': 'Developer'},
        {'empno': 1028, 'ename': "Pavan Kumar", 'job': 'Tester'},
        {'empno': 1029, 'ename': "Lokesh R", 'job': 'Clerk'},
        {'empno': 1030, 'ename': "Sandeep Reddy", 'job': 'Manager'},
        {'empno': 1031, 'ename': "Tejas Gowda", 'job': 'Developer'},
        {'empno': 1032, 'ename': "Naveen Kumar", 'job': 'Tester'},
        {'empno': 1033, 'ename': "Akash Singh", 'job': 'Developer'},
        {'empno': 1034, 'ename': "Yogesh Patil", 'job': 'Clerk'},
        {'empno': 1035, 'ename': "Dinesh Kumar", 'job': 'HR'},
        {'empno': 1036, 'ename': "Suraj Nair", 'job': 'Developer'},
        {'empno': 1037, 'ename': "Abhishek Sharma", 'job': 'Manager'},
        {'empno': 1038, 'ename': "Tarun Gupta", 'job': 'Tester'},
        {'empno': 1039, 'ename': "Vijay Kumar", 'job': 'Developer'},
        {'empno': 1040, 'ename': "Kishore Babu", 'job': 'Clerk'},
        {'empno': 1041, 'ename': "Raghavendra", 'job': 'Developer'},
        {'empno': 1042, 'ename': "Santosh Kumar", 'job': 'Tester'},
        {'empno': 1043, 'ename': "Imran Khan", 'job': 'Manager'},
        {'empno': 1044, 'ename': "Asif Ali", 'job': 'Developer'},
        {'empno': 1045, 'ename': "Salman Khan", 'job': 'HR'},
        {'empno': 1046, 'ename': "Farhan Akhtar", 'job': 'Developer'},
        {'empno': 1047, 'ename': "Zaid Khan", 'job': 'Tester'},
        {'empno': 1048, 'ename': "Irfan Pathan", 'job': 'Manager'},
        {'empno': 1049, 'ename': "Wasim Akram", 'job': 'Developer'},
        {'empno': 1050, 'ename': "Kapil Dev", 'job': 'Clerk'}
    ]
    
    context = {'employees' : emp_data}
    return render(request, 'employees.html', context)



def all_products(request):
    context={
        'products' :all_products 
    }


    return render(request, 'product.html', context)


import json
from django.shortcuts import render

def all_recipes(request):
    with open(r'C:\Users\ABHI\OneDrive\Desktop\DJANGO1\Twinkle\app\product.json') as file:
        data = json.load(file)

    return render(request, 'recipes.html', {
        'recipes': data['recipes']
    })


def homee(request):
    return render(request, 'home.html')