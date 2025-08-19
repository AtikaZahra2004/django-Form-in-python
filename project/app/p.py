x=input('enter any num')
# x='atika khan'
x = x.replace(' ','')
print(x)
print(x.isalpha())
if(x.replace(' ','')).isalpha():
    if len(x)<3:
        print('must be grater than 3 chrtr')
    elif len(x)>20:
        print('must be less than 20 chrtr')
    elif (len(x)>=3 and len(x)<=20):
        print('must be grtr than 3 n less thn 20 chrtr')
else:
    print('invalid')

      

    

