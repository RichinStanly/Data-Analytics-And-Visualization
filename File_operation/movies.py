# f=open("C:/Users/richi/Downloads/movies_cleaned_pandas.csv",'r')
# for i in f:
#     print(i)


#1.Rating above 4 movies name,year ,rating
#2.below 2000 name,year,duration
#3.each year release movie count
#4.release year above 2005 and rating above 4 name,year,rating
#5. A alaphabets movie collect

#1.

# f=open("C:/Users/richi/Downloads/movies_cleaned_pandas.csv",'r')
# for i in f:
#     data=i.rstrip('\n').split(',')
#     rating=data[4]
#     if rating > '4':
#         print(data[1:4])


#2.

# f=open("C:/Users/richi/Downloads/movies_cleaned_pandas.csv",'r')
# for i in f:
#     data=i.rstrip('\n').split(',')
#     index=data[2]
#     if index < '2000':
#         print(data[1:4])


#3.
# f=open("C:/Users/richi/Downloads/movies_cleaned_pandas.csv",'r')
# dic={}
# for i in f:
#     data=i.rstrip('\n').split(',')
#     year=data[2]
#     if year not in dic:
#         dic[year]=1
#     else:
#         dic[year]+=1
# for k,v in dic.items():
#     print(k,":",v)


#4.

# f=open("C:/Users/richi/Downloads/movies_cleaned_pandas.csv",'r')
# for i in f:
#     data=i.rstrip('\n').split(',')
#     year=data[2]
#     rating=data[4]
#     if year>'2005' and rating > '4':
#         print(data[1:4])

#5.

f = open("C:/Users/richi/Downloads/movies_cleaned_pandas.csv", "r")

for line in f:
    data = line.strip().split(",")
    title = data[1]
    if title[0] == "A":
        print(title)