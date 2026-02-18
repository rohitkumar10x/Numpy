import numpy as np

# ===========NumPy import karo aur version print karo.===============
print(np.__version__)

# ===========1D array banao jisme numbers ho: 10 se 20 tak.===========
ary_1D = np.array([84,211,2,24,81,])
print(f'{ary_1D.ndim}D')

# ============5 zeros ka array banao.=============
zeros_ary = np.zeros([5])
print(zeros_ary)

# ============5 ones ka array banao.=============
ones_ay = np.ones([5])
print(ones_ay)

# ===========3x3 ka identity matrix banao.==============
list1 = [5,4,5]
list2 = [6,5,8]
list3 = [6,9,3]
matrix = np.array([[list1,list2,list3]])
print(matrix)
print(f'{matrix.ndim}D')

# ============Array [1,2,3,4,5] ka sum aur mean nikalo.=============
ary_1D = np.array([84,211,2,24,81,])
print(ary_1D.sum())
print(ary_1D.mean())
print(ary_1D.max())
print(ary_1D.min())

# ============Array ka max aur min value find karo.=============
even_nu = np.arange(0,51,2)
print(even_nu)

# =============Random 5 numbers ka array banao.============
random = np.random.rand(5)
random1 = np.random.randint(0,50,5)
print(random)
print(random1)

# =========Array ka datatype print karo.================
ary = np.array([5,15,1,5])
print(type(ary))

# ============2D array (3x3) banao aur transpose nikalo.=============
list1 = [5,4,5]
list2 = [6,5,8]
list3 = [6,9,3]
array = np.array([list1,list2,list3])
print(array.ndim)
print(array.transpose())

# ==========Do arrays ka element-wise addition karo.============
list1 = [5,4,5]
list2 = [6,5,8]
ay = np.array([list1,list2])
print(sum(ay))

# ==============Do arrays ka multiplication karo.===================
ay1 = np.array([5,4,5])
ay2 = np.array([6,5,8])
print(np.multiply(ay1,ay2))

# ============Array reshape karo (1D → 2D)=============
ary1D = np.array([2,75,15,18,51,16])
ary2D = ary1D.reshape(2,-1)
print(ary1D)
print(ary2D)


# ==========Array slice karo (first 3 elements).==============
ary1D = np.array([2,75,15,18,51,16])
print(ary1D[0:3:1])

# ============Boolean indexing use karo: 10 se bade numbers filter karo.==============
ary1D = np.array([2,75,15,18,51,16])
result = ary1D[ary1D>15]
print(result)

# ==========Array sort karo.==============
ary1D = np.array([2,75,15,18,51,16])
print(np.sort(ary1D))
print(np.sort(ary1D)[::-1])

# ===========Unique elements find karo.================
ary1D = np.array([2,2,15,18,51,16])
result  = np.unique(ary1D)
print(result)


# ===============Diagonal elements nikaalo matrix se.===============
matrix = np.array([
    [24,78,45],
    [85,45,14],
    [82,52,11]
])
diagonal = np.diag(matrix)
print(diagonal)
print(f'{matrix.ndim}D')

# ===========Row sum aur column sum nikalo.===============
matrix = np.array([
    [2,7,4],
    [5,0,4],
    [2,2,1]
])
columnSum = np.sum(matrix,axis = 0)
Row_Sum = np.sum(matrix,axis = 1)
print(columnSum)
print(Row_Sum)

# ===========Random 4x4 matrix banao aur uska inverse nikalo.================
RandMatix  = np.random.randint(1,11,size=(4,4))
Inverse = np.linalg.inv(RandMatix)
print('Original Matrix =',RandMatix)
print('Inverse = ',Inverse)

# =============Matrix multiplication karo (dot product).==================
first_ary = np.array([
    [5,8,5],
    [5,7,6]
])
scd_ary = np.array([
    [3,8,1],
    [9,8,6],
    [2,4,1]
])
print(np.dot(first_ary,scd_ary))

# ===========Standard deviation aur variance find karo.==============
first_arry = np.array([30,40,35,39,32,36])
second_arry = np.array([30,70,10,40,39,20])
print(np.mean(first_arry))
print(np.mean(second_arry))
print(np.var(first_arry))
print(np.std(second_arry))

# ==============Ek array me se duplicates remove karo without using Python set.==================
aray = np.array([5,5,4,6,41,3,7,5])
re_dup = np.unique(aray)
print(re_dup)

# ==========Array me 5 largest numbers find karo.=============
aray = np.array([5,5,8,65,9,4,6,41,3,7,5])
sort_asc = np.sort(aray)
sort_desc = sort_asc[::-1]
print(sort_desc[0:5])

# ==========even numbers ko -1 se replace karo.=========
aray = np.array([8,65,9,4,6,41,3,7,5])
rep_vlu= np.where(aray%2==0,-1,aray)
print(rep_vlu)

# =====Two arrays ka common elements find karo.======
aray = np.array([8,65,9,4,6,41,3,7,5])
aray1 = np.array([8,3,5,6,41,25,2])
common_valu = np.intersect1d(aray,aray1)
print(common_valu)