## Question
![](/assets/q_idempotency.png)
## Response Section

Idempotency
In development term idempotency refer to performing an operation multiple times to get same result. 
This also can be view as excuting function/method multiple times that do one thing/job and get same 
result out of it. In API development, GET, PUT, and DELETE methods are idempotency since their jobs are 
read, update, and remove.

url = "https://exampleURL.com"
with urllib.request.urlopen(url) as response:
    data = response.read().decode('utf-8')
    json_data = json.loads(data)
    return data

This is an example of how fetching data from url. As you can see, it has only one job of reading data and nothing else.