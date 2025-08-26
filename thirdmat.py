import matplotlib.pyplot as plt 

x=['a','b','c','d','e']
y=[12,15,20,30,12]
plt.bar(x,y,color=['red','blue','green','yellow','purple'])
plt.xlabel('sales')
plt.ylabel('days')
plt.title('sales vs days')
plt.show()