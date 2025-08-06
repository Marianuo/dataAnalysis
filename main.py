import pandas as pd
df = pd.read_csv('AB_NYC_2019.csv')
#Part 1 Q1
price_under_hundo=df['price']<100 #Mask for prices under 100
print(df[price_under_hundo][['price']])#Applying the mask to the dataframe
#Q2
min_reviews_min_nights = (df['number_of_reviews']) < 100 & (df['minimum_nights'] > 3)  #Mask for num reviews under 100 and for minimal nights greater than 3
print(df[min_reviews_min_nights][['number_of_reviews','minimum_nights']]) #Combining
#Q3
finding_manhattan=df['neighbourhood_group'] == 'Manhattan'#Mask for finding the Manhattan neighbourhood group
print(df[finding_manhattan][['neighbourhood_group']]) #Applying  the mask to the dataframe
#Q4
finding_room=(df['room_type']=='Private room') & ((df['price'] >= 50) & (df['price'] <= 100)) #Masking to find the private rooms and the price range between 50 and 100
print(df[finding_room][['room_type','price']]) #Applying the mask to the dataframe
#Q5
print(df['neighbourhood_group'].unique()) #Found the unique values in neighbourhood_group
data = df.groupby('neighbourhood_group') #Grouping them by neightbourhoods
brooklyn_mean = data['price'].mean()['Brooklyn'] #The price mean for brooklyn
print("Brooklyn mean: ", brooklyn_mean)#printing
manhattan_mean = data['price'].mean()['Manhattan'] #the price mean for manhattan
print("manhattan mean: ", manhattan_mean)#printing
queens_mean = data['price'].mean()['Queens']#the price mean for queens
print("Queens mean: ", queens_mean)#printing
staten_island_mean = data['price'].mean()['Staten Island']# the price mean for staten island
print("Staten Island mean: ", staten_island_mean)#printing
bronx_mean = data['price'].mean()['Bronx']#the price mean for bronx
print("Bronx mean: ", bronx_mean)#printing
within_mean_neighbourhood = (((df['neighbourhood_group']=='Bronx') & (df['price']<bronx_mean)) | ((df['neighbourhood_group']=='Manhattan')  & (df['price']<manhattan_mean)) | ((df['neighbourhood_group']=='Staten Island') & (df['price']<staten_island_mean)) | ((df['neighbourhood_group']=='Queens') & (df['price']<queens_mean)) | ((df['neighbourhood_group']=='Brooklyn') & (df['price']<brooklyn_mean)))
print(df[within_mean_neighbourhood][['neighbourhood_group','price']])
#Q6
fifty_feedbacks_ten_days = (df['number_of_reviews'] > 50) & (df['availability_365'] < 10) #Masking
print(df[fifty_feedbacks_ten_days])#printing
#Q7
min_five_price_twohundo = (df['price']) > 200 & (df['minimum_nights'] < 5) #masking
print(min_five_price_twohundo)
#Q8
host_more_than_three = (df['calculated_host_listings_count']) > 3 #masking
print(df[host_more_than_three]['host_name'].unique()) #prining the unique values as asked for in the question
#Q9
manhattan_four_review_price_onefifty= (df['neighbourhood_group'] == 'Manhattan') & (df['reviews_per_month'] > 4) & (df['price']<150) #masking
print(df[manhattan_four_review_price_onefifty]) #masking
#Part 2 Q1
data = df.groupby('room_type') #grouping by room types
print(data['price'].mean()) #finding the means
#Q2
data = df.groupby('room_type')
print(data['number_of_reviews'].mean())
#Q3
data = df.groupby('host_name')
print(data['calculated_host_listings_count'].mean())
#Q4
data= df.groupby('room_type')
print(data.agg({"price":["min","max"]}))
#Q5
data= df.groupby('room_type')
print(data['availability_365'].sum())
#Q6
data= df.groupby(['room_type','neighbourhood_group']).agg({"price":["mean"]}) #
print(data)
#Q7
data=df.groupby('neighbourhood_group').agg({"calculated_host_listings_count":["max","count"]})
print(data)
#Q8
data= df.groupby('host_name')
host_with_most_rentals_rMean = df.loc[df['host_name']==data.agg({"reviews_per_month":"max"})['reviews_per_month'].idxmax()]['number_of_reviews'].mean()
print(host_with_most_rentals_rMean)
#Q9
data = df.groupby('neighbourhood_group').agg({"minimum_nights":"sum"})
print(data)
#the answer for the question Q2.I is that if you're renting 0 nights it means that you're not renting at all which wouldn't make sense to exist in the datafile in the first place.
#Q10
data = df.groupby('neighbourhood_group')
print(data.agg({"price":"var"}))
print(data['price'].var().max())
#PART3 Q(20)
bins = [0,51,101,151,201] #creating the bins for price ranges as asked for [x,y)
price_levels= ['cheap','normal','expensive','very expensive'] #the price levels
data = df
data['price_level']= pd.cut(df['price'],bins,labels=price_levels,right=True) #creating a new column in the dataframe giving it's prices by the method cut with the
 #binds and price levels we decided (right = true) means leftside is included and right side isn't
print(data.groupby('price_level').count()['price'])
#Q(21)
s=[]
for nb in df['neighbourhood_group'].unique():
    if df[(df['neighbourhood_group']== nb) & (df["room_type"]=='Entire home/apt')].shape[0]>50:
        s.append(nb)
print(s)
print(len(s))
data = (df['neighbourhood_group'].isin(s))& (df["room_type"]=='Entire home/apt')# the original way i did this is below this line, searching in google for abit made me find the function isin() to make it better and more efficient!
#data = ((df['neighbourhood_group']== s[0]) & (df["room_type"]=='Entire home/apt')) | ((df['neighbourhood_group']== s[1]) & (df["room_type"]=='Entire home/apt')) | ((df['neighbourhood_group']== s[2]) & (df["room_type"]=='Entire home/apt')) | ((df['neighbourhood_group']== s[3]) & (df["room_type"]=='Entire home/apt')) | ((df['neighbourhood_group']== s[4]) & (df["room_type"]=='Entire home/apt')) a better way to do this is written above:
print(df[data].groupby(['neighbourhood_group','room_type']).agg({"price":"mean","number_of_reviews":"mean","availability_365":"mean"}).sort_values(by='price',ascending=False))#simple print with a price sort decending
#Q(22)
data = df.groupby(['room_type']).agg({"price":"mean","number_of_reviews":"mean"})#grouping by and aggregation for the price means and reviews mean
entire_home_median=data['number_of_reviews']['Entire home/apt'] #Entire home apt median
private_room_median=data['number_of_reviews']['Private room'] # private room median
shared_room_median=data['number_of_reviews']['Shared room'] # shared room median
data_q_5 = df[(((df['room_type']=='Entire home/apt') & (df['number_of_reviews']<entire_home_median)) | ((df['room_type']=='Private room')  & (df['number_of_reviews']<private_room_median)) | ((df['room_type']=='Shared room') & (df['number_of_reviews']<shared_room_median)))]
#filtering by the medians for each unique room type
print(data_q_5)#printing
data = df.groupby(['neighbourhood_group','room_type']).agg({"price":"mean"}) #resetting
s1=[] #a list to save the results of neighbourhoods in which the entire home apts mean price is 1.2 bigger than the private room median price
for nb in df['neighbourhood_group'].unique(): # for loop for to check each neighbourhood room types ( entire home apts prices and private room prices)
 if (data.loc[nb,'Entire home/apt']['price'] > 1.2*data.loc[nb,'Private room']['price']): # the logical question
     s1.append(nb) #saving the results of The if above
data = df['neighbourhood_group'].isin(s1) # a mask isin is a function we used before, also explained!
print(df[data].groupby(['neighbourhood_group','room_type']).agg({"price":"mean"})) #printing by filtering and groupby and aggregations.
#Q(23)
data = df.groupby(['neighbourhood_group','room_type']).agg({"price":"mean","number_of_reviews":"mean","availability_365":"mean"}) #grouping by neightbourhood_group and room_type while also aggregating
bronx_list=data.loc['Bronx'] #creating a list for each neighbourhood group
brooklyn_list=data.loc['Brooklyn']#look above
manhattan_list=data.loc['Manhattan']#look above
queens_list=data.loc['Queens']#look above
staten_list=data.loc['Staten Island']#look above
dic1={'Bronx':{'Entire home/apt':bronx_list.iloc[0],'Private room':bronx_list.iloc[1],'Shared room':bronx_list.iloc[2] },'Brooklyn':{'Entire home/apt':brooklyn_list.iloc[0],'Private room':brooklyn_list.iloc[1],'Shared room':brooklyn_list.iloc[2]},'Manhattan':{'Entire home/apt':manhattan_list.iloc[0],'Private room':manhattan_list.iloc[1],'Shared room':manhattan_list.iloc[2]},'Staten Island':{'Entire home/apt':staten_list.iloc[0],'Private room':staten_list.iloc[1],'Shared room':staten_list.iloc[2]},'Queens':{'Entire home/apt':queens_list.iloc[0],'Private room':queens_list.iloc[1],'Shared room':queens_list.iloc[2]}}
#Creating a dictionary with the neighbourhood group names as keys with a dictionary inside it that has each room type for
# each neighbourhood type group type containing the values of price means, review means and availibity means.
print(dic1)# printing
s=[] #an empty list
for nb in df['neighbourhood_group'].unique(): #a for loop for each unique in df neighbourhood group
    if data.loc[nb].sort_values(by='price',ascending=False).iloc[0]['price']-data.loc[nb].sort_values(by='price',ascending=False).iloc[2]['price']>100: #this line takes each neighbourhood group, sorts it by prices from highest to lowest and then we deduct the top price (because it's the highest) from the bottom price (because it's the lowest)
     s.append(nb) #saving the values that pass the logical question above
print(s)# printing results