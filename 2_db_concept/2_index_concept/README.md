## Question
![](/assets/q_indexing.png)
## Response Section

Database Indexing
Like a book, database keep its data with index, which we normally know it as column. If database doesn't have these, 
then everytimes we do data searching then we have to look through everythings. Hence, these indexing help us by telling 
database to into these column instead of everythings. In summary, it help database read faster. However, indexing come 
with costs. Firstly, it slow down the writing part, where database have to update everythings relate to that index and 
keep data sorted. Secondly, index is not originally a part of database's data which mean we have to keep these overhead 
data in database. And lastly, indexing is highly have impact on unique data/value. If column keep common data like boonlean 
then it is wasteful.