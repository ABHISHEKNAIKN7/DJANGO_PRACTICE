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
        {
        'empno' : 100,
        'ename' : 'Hello',
        'job' : 'SE'

    },
    {
        'empno' : 101,
        'ename' : 'Hello',
        'job' : 'SE'

    },
    {
        'empno' : 102,
        'ename' : 'Hello',
        'job' : 'SE'

    },
    {
        'empno' : 103,
        'ename' : 'Hello',
        'job' : 'SE'

    },
    {
        'empno' : 104,
        'ename' : 'Hello',
        'job' : 'SE'

    },
    {
        'empno' : 105,
        'ename' : 'Hello',
        'job' : 'SE'

    },
    {
        'empno' : 106,
        'ename' : 'Hello',
        'job' : 'SE'

    },
    {
        'empno' : 107,
        'ename' : 'Hello',
        'job' : 'SE'

    },
    {
        'empno' : 108,
        'ename' : 'Hello',
        'job' : 'SE'

    },
    ]
    context = {'employees' : emp_data}
    return render(request, 'employees.html', context)