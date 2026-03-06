import math
p1=981
g = 9.794
l = 2.00e-3
b = 8.23e-3
p = 1.013e5
d = 5.00e-3
n = 1.83e-5
e=1.602e-19
# cout<<"先输入时间,再输入电压:"<<endl;
# cin >> t>>u;
t,u=input('先输入时间,再输入电压:').split()
t=float(t)
u=int(u)
r = math.sqrt(9*n*l / (2 * p1*g*t))
x1 = ((n*l) / (t*(1 + b / (p*r))))
x2 = x1*x1*x1
x = math.sqrt(x2)
q = 18 * 3.14*x*d / (math.sqrt(2 * p1*g)*u)
n1=q/(1.6e-19)
if(n1-int(n1)>=0.5):
  n1=int(n1)+1;
elif(n1-int(n1)<0.5 or n1-int(n1)>=0):
  n1=int(n1);
else:
  print('error')
e1=q/n1;
# cout << "半径r= "<<r <<endl;
# cout<<"电量q= "<< q<<endl;
# cout<<"油滴所带基本电荷n= "<<n1<<endl;
# cout<<"实验数据所得电荷量e= "<<e1;
wucha=(e-e1)/e*100
print('半径r= ',r)
print('电量q= ',q)
print('油滴所带基本电荷n= ',n1)
print('实验数据所得电荷量e= ',e1)
print('误差= ',wucha)