import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

#importing the dataset
df = pd.read_csv(r"Global YouTube Statistics.csv", encoding='ISO-8859-1')

#basic operations
pd.set_option("display.max_rows", None)
pd.set_option("display.max_columns", None)
print(df.head())

print(df.tail())

print(df.info())
print(df.shape)
print(df.columns)

#data cleaning
df['country_rank'] = df['country_rank'].fillna(888)
#filling the empty country_rank values by the last rank
df['channel_type'] = df['channel_type'].fillna(df['channel_type'].mode()[0])
#assigning the empty values of channel_type column with the most frequent channel_type
df['category'] = df['category'].fillna(df['category'].mode()[0])
#assigning the empty values of category column with the most frequent category
df['Country of origin'] = df['Country of origin'].fillna(df['Country of origin'].mode()[0])
df['Country'] = df['Country'].fillna(df['Country'].mode()[0])
df['Abbreviation'] = df['Abbreviation'].fillna(df['Abbreviation'].mode()[0])
#similarly filling the missing valeus of Country, Abbreviation, Country of origin with mode
df['created_month'] = df['created_month'].fillna(df['created_month'].mode()[0])
df['Latitude'] = df['Latitude'].fillna(df['Latitude'].mode()[0])
df['Longitude'] = df['Longitude'].fillna(df['Longitude'].mode()[0])

#dropping some rows according to the columns as the missings values are very less
df.dropna(subset = "subscribers", inplace = True)
df.dropna(subset = "video_views_rank", inplace = True)
df.dropna(subset = "created_year", inplace = True)
df.dropna(subset = 'created_date', inplace = True)

#treating missing values of the video_views_for_the_last_30_days
sns.boxplot(y = 'video_views_for_the_last_30_days', data = df)
plt.show()
#from the box plot seen there are a lot of outliers hence we will replace missing values with the median
df['video_views_for_the_last_30_days'] = df['video_views_for_the_last_30_days'].fillna(df['video_views_for_the_last_30_days'].median())
#now similarly check for subscribers_for_last_30_days
sns.boxplot(y = "subscribers_for_last_30_days", data = df)
plt.show()
#here also there are a lot of outliers so replace missing values by median insted of mean
df['subscribers_for_last_30_days'] = df['subscribers_for_last_30_days'].fillna(df['subscribers_for_last_30_days'].median())
#now for 'Gross tertiary education enrollment (%)', 'Population', 'Unemployment rate', 'Urban_population'
sns.boxplot(y = "Gross tertiary education enrollment (%)", data = df)
plt.show()
#from this boxplot we can see that there are no ouliers hence we will use mean to replace the missing values
df['Gross tertiary education enrollment (%)'] = df['Gross tertiary education enrollment (%)'].fillna(df['Gross tertiary education enrollment (%)'].mean())
#Population
sns.boxplot(y = "Population", data = df)
plt.show()
#there are some (few) outliers present so we will use median to replace the missing items  
df['Population'] = df['Population'].fillna(df['Population'].median())
#Unemployment rate
sns.boxplot(y = 'Unemployment rate', data = df)
plt.show()
#there are no outliers so use mean
df['Unemployment rate'] = df['Unemployment rate'].fillna(df['Unemployment rate'].mean()) 
#Urban_population
sns.boxplot(y = "Urban_population", data = df)
plt.show()
#there are outliers present(one) so we will use median
df['Urban_population'] = df['Urban_population'].fillna(df['Urban_population'].median()) 

#now the only remaining channel_type_rank
channel_type_rank_series = df['channel_type'].value_counts()
# Fill missing values in 'channel_type_rank' using the predefined map
df['channel_type_rank'] = df['channel_type_rank'].fillna(df['channel_type'].map(channel_type_rank_series))
#df['channel_type'].map(channel_type_rank_series) generates a new Series where each channel_type is replaced by its corresponding rank from channel_type_rank_series.


#Question 1
sorted_subcribers_data_frame = df.sort_values(by = 'subscribers', ascending = False)
#sorts the dataframe in descending order with respect to number of subscribers 

for i in range(10):
    print(sorted_subcribers_data_frame['Youtuber'][i])
   
#this prints the top ten youtube channels in the world based on subscribers

#Question 2
avg_subs_based_on_category = df.groupby(['category'])['subscribers'].mean()
#calcualtes the mean of subscribers within a category and stores in a series
category_subs_max = avg_subs_based_on_category.idxmax()
#gets the maximum index of the series
print(f"The category with highest average of subscribers is {category_subs_max}")
#Question 3
avg_videos_upload_category = df.groupby(['category'])['uploads'].mean()
print("Category wise average number of uploads on YouTube channels")
print(avg_videos_upload_category)
#this prints a series with indexes as Categories and average number of uploads in each category
plt.figure(figsize = (21, 12))
plt.bar(avg_videos_upload_category.index, avg_videos_upload_category.values)
plt.xlabel('Categories')
plt.ylabel('Average No of uploads')
plt.show()

#Question 4
country_value_counts = df['Country'].value_counts()
#sorting the series in descending order 
country_value_counts.sort_values(ascending = False)
print(country_value_counts.index[:5])
#this prints a list containing top 5 countries with highest number of youtube channels in descending order 

#Question 5
grouped_category_channel_type = df.groupby(['category', 'channel_type'])['channel_type'].value_counts()
print(grouped_category_channel_type)

#creating a heatmap to show the above data
grouped_category_channel_type_1 = df.groupby(['category', 'channel_type'])['channel_type'].count().unstack(fill_value = 0)
#unstack converts the grouped series into a dataframe with category as rows and channel_type as column
#fill value = 0 replaces 'nan' (where channel_type and category have no intersection) in empty places with '0'
#creating a heat map for showing the distrbution
plt.figure(figsize = (10, 8))
sns.heatmap(grouped_category_channel_type_1, annot = True, cmap = 'YlGnBu', fmt = 'd')
plt.title('Distribution of Channel Types Across Categories')
plt.xlabel('Channel Type')
plt.ylabel('Category')
plt.show()

#Question 6 
subs_corr_views = df['subscribers'].corr(df['video views'])
if subs_corr_views > 0.3:
    print("Yes, there is a correlation.")
else:
    print("There is no correlation.")
    
print("The correlation value is",subs_corr_views)
#this gives the correlation between subscribers and video views

#Question 7 
category_income_data = df.groupby(['category'])[['highest_monthly_earnings', 'lowest_monthly_earnings']].mean()
print(category_income_data)
# Create a grouped bar chart
categories = category_income_data.index
x = np.arange(len(categories))  # the label locations
width = 0.35  # the width of the bars

fig, ax = plt.subplots(figsize=(20, 8))

# Plot bars
bars1 = ax.bar(x - width/2, category_income_data['highest_monthly_earnings'], width, label='Highest Monthly Earnings', color='skyblue')
bars2 = ax.bar(x + width/2, category_income_data['lowest_monthly_earnings'], width, label='Lowest Monthly Earnings', color='orange')

# Add labels and title
ax.set_xlabel('Category')
ax.set_ylabel('Average Monthly Earnings')
ax.set_title('Variation of Avg Monthly Earnings Across Categories')
ax.set_xticks(x)
ax.set_xticklabels(categories)
ax.legend()
plt.tight_layout()
plt.show()

#Question 8
#first we will see the central tendencies 
print("The average subscribers gained across all youtube channels is", df['subscribers_for_last_30_days'].mean())
print("The median of subscribers gained across all youtube channels is", df['subscribers_for_last_30_days'].median())
print('The standard deviation about the mean of subscribers gained across all youtube channels is', df['subscribers_for_last_30_days'].std())

#box plot
sns.boxplot(y = "subscribers_for_last_30_days", data = df)
plt.title("box plot for subscribers gained over last 30 days")
plt.show()

#central tendencies with respect to a particular category
subs_category_group_mean = df.groupby(['category'])['subscribers_for_last_30_days'].mean()
subs_category_group_median = df.groupby(['category'])['subscribers_for_last_30_days'].median()
subs_category_group_std = df.groupby(['category'])['subscribers_for_last_30_days'].std()

print("Category wise mean of the subscribers gained across all youtube channels is", subs_category_group_mean)
print("Category wise median of the subscribers gained across all youtube channels is", subs_category_group_median)
print("Category wise standard deviation of the subscribers gained across all youtube channels is", subs_category_group_std)

#creating a bar plot for the category wise mean
plt.figure(figsize = (20,8))
plt.bar(subs_category_group_mean.index, subs_category_group_mean.values)
plt.xlabel('Category')
plt.ylabel('Average subscribers gained over last 30 days')
plt.show()

#its correlation with other variables
numeric_df = df.select_dtypes(include = ['int64', 'float64'])
corr_subs_30_days = numeric_df.corrwith(numeric_df['subscribers_for_last_30_days'])
print(corr_subs_30_days)

#Question 9
sns.boxplot(y = 'lowest_yearly_earnings', data = df)
plt.title('box plot for the lowest yearly earnings of youtube channels')
plt.show()

sns.boxplot(y = 'highest_yearly_earnings', data = df)
plt.title('box plot for the highest yearly earnings of youtube channels')
plt.show()

#Question 10
datewise_value_count = df['created_date'].value_counts()
print(datewise_value_count)
plt.figure(figsize = (20,8))
plt.bar(datewise_value_count.index, datewise_value_count.values)
plt.xlabel('Dates')
plt.ylabel('Number o YouTube channels created')
plt.show()

monthwise_value_count = df['created_month'].value_counts()
print(monthwise_value_count)
plt.figure(figsize = (10,8))
plt.bar(monthwise_value_count.index, monthwise_value_count.values)
plt.xlabel('Months')
plt.ylabel('Number of YouTube channels created')
plt.show()

yearwise_value_count = df['created_year'].value_counts()
print(yearwise_value_count)
plt.figure(figsize = (10,8))
plt.bar(yearwise_value_count.index, yearwise_value_count.values)
plt.xlabel('Years')
plt.ylabel('Number of YouTube channels created')
plt.show()
#yearwise trend initially increases and then decreases

#trend between the subscribers of the channels and their respective created years
plt.figure(figsize = (10,8))
plt.bar(df['created_year'], df['subscribers'])
plt.xlabel('Created Year')
plt.ylabel('Subscribers')
plt.title('Created_year v/s Subscribers')
plt.show()

#Question 11
country_education = df.groupby('Country')['Gross tertiary education enrollment (%)'].mean()
aligned_education = country_education.reindex(country_value_counts.index)
print(aligned_education.index)
print(country_value_counts.index)
corr_gross_country = aligned_education.corr(country_value_counts)
print("The correlation between the Gross tertiary education enrollment (%) and the number of youtube channels in the country is", corr_gross_country)

#Question 12
top_country_channels = df['Country of origin'].value_counts().head(10).index
print(top_country_channels)
top_country_channels_df = df[df['Country of origin'].isin(top_country_channels)]
#print(top_country_channels_df)
unemployment_rate_in_top_countries = top_country_channels_df.groupby('Country of origin')['Unemployment rate'].mean()
print(unemployment_rate_in_top_countries)
unemployment_rate_in_top_countries.sort_values(ascending = False, inplace = True)

print(unemployment_rate_in_top_countries)
plt.figure(figsize = (16, 8))
plt.bar(unemployment_rate_in_top_countries.index, unemployment_rate_in_top_countries.values)
plt.xlabel('Countries with most number of YouTube channels')
plt.ylabel('Unemployment Rate')
plt.show()

#Question 13
country_avg_urban_population = df.groupby('Country of origin')['Urban_population'].mean()
country_avg_population = df.groupby('Country of origin')['Population'].mean()
print("The average percentage of urban population in countries with YouTube channels is", ((country_avg_urban_population.mean())/(country_avg_population.mean()))*(100),"%")

#Question 14
latitude_counts = df.groupby('Latitude')['Youtuber'].count()
longitude_counts = df.groupby('Longitude')['Youtuber'].count()
print("Number of youtube channels on a particular latitude")
print(latitude_counts)
print("Number of youtube channels on a particular longitude")
print(longitude_counts)

#Creating a density heatmap using kdeplot
plt.figure(figsize=(12, 8))
sns.kdeplot(x=df['Longitude'], y=df['Latitude'], cmap="icefire", fill=True, bw_adjust=0.5)

plt.title('Heatmap Showing Density of YouTube Channels Globally', fontsize=16)
plt.xlabel('Longitude')
plt.ylabel('Latitude')
plt.show()

#Question 15
country_wise_subs_avg = df.groupby('Country')['subscribers'].mean()
print(country_wise_subs_avg)
country_wise_population = df.groupby('Country')['Population'].mean()
print(country_wise_population)
subs_corr_population = country_wise_population.corr(country_wise_subs_avg)
print("The correlation between the average subscribers of YouTube channels of ine country and the country's population is",subs_corr_population)

#Question 16
top_10_countries_with_channels = df['Country'].value_counts().head(10)
population_data = df.groupby('Country')['Population'].mean()
mapped_population = top_10_countries_with_channels.index.map(population_data)
print(mapped_population)
plt.figure(figsize=(12, 6))  # Increase width to 12 inches
plt.bar(top_10_countries_with_channels.index, mapped_population)
plt.xlabel("Top 10 countries with YouTube Channels")
plt.ylabel("Their population")
plt.show()

#Question 17
unemployment_last_30_days_subs_corr = df['subscribers_for_last_30_days'].corr(df['Unemployment rate'])
print("The covarience between subscribers_for_last_30_days and Unemployment rate is",unemployment_last_30_days_subs_corr, "which is almost near 0 hence we can say no correlation exists between them.")

#Question 18
video_views_30_channel_types = df.groupby('channel_type')['video_views_for_the_last_30_days'].mean()
plt.figure(figsize=(18,6))
plt.bar(video_views_30_channel_types.index, video_views_30_channel_types.values)
plt.xlabel("Channel Types")
plt.ylabel("Average views in last 30 days")
plt.show()

#Question 19
#as we don't have any data related to when where the videos uploaded i will try to find the trends between created_year, created_month of the channel and uploads by the channel
grouped_over_created_month = df['created_month'].value_counts()
plt.figure(figsize = (15, 6))
plt.bar(grouped_over_created_month.index, grouped_over_created_month.values)
plt.xlabel("Months")
plt.ylabel("Number Of YouTube channels created in that month")
plt.show()

#we can also see the trend of average videos uploaded per year with respect to their created_month of youtube channel
df['uploads_per_year'] = df['uploads']/(2025 - df['created_year'])
uploads_per_year = df.groupby('created_month')['uploads_per_year'].mean()
plt.figure(figsize = (12,9))
plt.bar(uploads_per_year.index, uploads_per_year.values)
plt.xlabel("Months")
plt.ylabel("Average no. of uploads done per year by the youtube channels created in the particular month")
plt.show()

#Question 20
#first we will map the months to its number like Jan = 1, Feb = 2, etc
month_mapping = {
    'Jan': 1, 'Feb': 2, 'Mar': 3, 'Apr': 4, 
    'May': 5, 'Jun': 6, 'Jul': 7, 'Aug': 8, 
    'Sep': 9, 'Oct': 10, 'Nov': 11, 'Dec': 12
}

df['created_month_num'] = df['created_month'].map(month_mapping)
#calculating total number of months of from creating of youtube channel till now and storing the values in "total_months" column
df['total_months'] = (12-df['created_month_num']) + (2025 - df['created_year'] - 1)*12
#calculating the average number of subscribers gained by the youtube channels per month and storing it in "average_subscribers_gained_per_month_till_now" column
df["average_subscribers_gained_per_month_till_now"] = df['subscribers']/df['total_months']
print(df['average_subscribers_gained_per_month_till_now'].head(10))
#this shows the average number of subscribers gained per month of the first 10 youtube channels from the cleaned csv file
print(df['average_subscribers_gained_per_month_till_now'].sort_values(ascending = False).head(10))
result = df[df['average_subscribers_gained_per_month_till_now'].isin(df['average_subscribers_gained_per_month_till_now'].sort_values(ascending = False).head(10))][['Youtuber', 'average_subscribers_gained_per_month_till_now']]
# Ensuring the order is maintained as in target_uploads_series
result = result.set_index('average_subscribers_gained_per_month_till_now').reindex(df['average_subscribers_gained_per_month_till_now'].sort_values(ascending = False).head(10)).reset_index()
print(result)