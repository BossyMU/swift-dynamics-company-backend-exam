## Question
![](/assets/q_data_format.png)
## Response Section

Protocal Buffer VS JSON
Eventhough they look similar and both are data serialization formats as well as serve the same purpose of
exchanging data between services, they are created to serve different purposes. JSON is trend to lead toward more 
human side, where its easiler to read, debugging, and setup without complicated steps. Whereas, Protocal Buffer 
is for quality purpose. It's faster, smaller and can be transfer with large quality of data to save the bandwidth.

JSON PROS
1. Json is universal web standard for app/web development, so it's easy to integrate.
2. Highly Flexible is another benefit to go for json format, which mean you can adjust it on spot.
3. As aforementioned, Json is more human-like as it's easy for reading.
4. Less setup comparing to protocal buffer

JSON CONS
1. Slow Performance. Since it's human-like, it need to be parsing and the larger json object the slower it take.
2. Large Payload Size. Sometimes json request could include some useless info, so it could be unnecessary large.

Protocal Buffer PROS
1. Type Stricted. you have to declare every type in protobuf. This help your code to be strict, which help reduce bug and 
careless mistake.
2. Compact. Protobuf is surprisingly small. This cause protobuf to be extremely fast and allow developer to send big data over 
network to save bandwidth. 
3. Efficiency. In protobuf, you can control what you receive and send over. This help reduce redundancy unlike normal API JSON, where 
you have to send everything.

Protocal Buffer CONS
1. Unreadable. When protobuf communicate between service, it send as binary stream. If you didn't parse it, it's unreadable.
2. Complex Step. Protobuf require proto schema file both on receiving side and sending side, which could be unmatch during development.
And of top of that, you need to run protoc everytime to compile schema.
3. Poor Integration. Unlike Json where it's universal standard format. Web browsers doesn't use binary streams. Therefore, JavaScript is 
unable to understand unless it has translation layer.