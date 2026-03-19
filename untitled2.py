# nesting



users  = {
    'ali': {
        'yili':1990,
        'malumot': 'oliy',
        'tillar':['c++','js','css']
        },
    'aziz' :{
        'yili':2008,
        'malumot':"o'rta",
        'tillar': ['python', 'html']
        },
    'lazizbek':{
        'yili':1998,
        'malumot' : 'oliy',
        'tillar':['c', 'c#']
        }
    
}


for k, v  in users.items():
    print(f"ismi {k.title()} {v['yili']}da tug'ilgan, ma'lumoti {v['malumot']} biladigan tillari ")
    for items in v['tillar']:
        print(items)