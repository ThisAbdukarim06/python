# lug'atlar



meva = {'nomi':'olma','soni':5,'narxi':2300, 'manzil':'qashqadaryo viloyati kasbi tumani maymanoq qishlogi'}

print(f"salom siz {meva['nomi']} meva harid qildingiz, siz {meva['soni']}ta  {meva['soni']} so'mdan xarid qildingiz manzil {meva['manzil']} oborish boraniz")

meva['nomi'] = 'banan'

meva['narxi'] = 4300

print(f"salom  siz {meva['nomi']} mevasini xarid qildingiz va uning narxi {meva['narxi']}")

meva['shahar'] = "qarshi shahar"

print(f"{meva['shahar']}")



user = {
        
        'ism':'abdukarim',
        'yosh':20,
        'fakultet':'kiberxafsizlik injiringi',
        'kurs':'4-kurs'
        }

for key,value in user.items():
    print(f"Key: {key.title()}")
    print(f"Value: {value}\n");
    
for k,v in user.items():
    print(f"{k.title()}:{v}\n")
    



for k,v in user.items():
    if( v == 'abdukarim' ):
        print(f"{k} {v.title()} ")
    else:
        print("bu user abdukarim emas")
        


        



        
        
        
