from django import template

register = template.Library()

@register.filter
def sample(value):
    out=''
    for i in range(len(value)):
        if i%2==0:
            out += value[i].upper()
        else:
            out += value[i].lower()
    return out
    

@register.filter
def Divisible(value, arg):
    if value % arg ==0:
        return "{divisible}"
    return '{not divisible}'


@register.filter
def adding(value, arg):
    return value+arg

@register.filter
def replace(value, args):
    old, new = args.split(",")
    return value.replace(old, new)


@register.filter
def even_odd(value, arg):
    return value % arg ==0


@register.filter
def Divisibleby(year, arg):
    return year % arg ==0
