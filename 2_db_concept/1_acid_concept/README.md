## Question
![](/assets/q_acid.png)
## Response Section
ACID stand for Atomicity, Consistency,Isolation, and Durability.

Atomicity
Atomicity or in another word "All or nothing". This refer to keeping every in single unit or tranction.
In order to keep database clean and correctness, when application add/commit new data to database if there
is mistake in business logic or cause other data to misrespresent, it will reject everything altogether and 
rollback to the previous form. In application perspective, it will tie everything together before commit 
the data to database, and if there is failure then reject it. For database, when it receive data from application 
and it goes against the database's rule then it will reject the whole transaction.

Consistency
Consistency is all about database integrity. Normally, database does have rule correspond to the data in order to 
keep it correctness, for example bank balance could not be less than 0. Therefore database does keep checking these 
constraints. While application, will do validation in data before pass and commit to database.

Isolation
Isolation refer to data being independence. While doing the commit, database and data would not see other data and vice versa. 
Therefore, this usually lead to common mistake as race condition. So, we usually isolate these data to commit one at a time, for example, 
double booking on the same event. In database, we often do pessimistic/optimistic lock to ensure we would not and same data in the same millisecond.
In application will focus on the same principle, where it ensure that it would not have any race condition nor deadlock in application level.

Durability
Durability refer to data's persistence. Once its commited, it will change permanently. In order to avoid data failure, database will 
write the data on the log first then response back with successful message or failure message. These logs are kept for future purpose like 
rollback or server crash down in-between then it will write the rest. In application, it will wait for database single before it move on 
to do something else.