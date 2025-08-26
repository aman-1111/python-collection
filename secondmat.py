import matplotlib.pyplot as plt 
x=[1,2,3,4,5]
y=[3,6,12,8,10]
plt.plot(x,y,marker='.',linestyle=':',color='b',label='gillete guard')
plt.title('gillete guard')
plt.xlabel('days')
plt.ylabel(
    'sales'
)
plt.legend()
plt.show()
