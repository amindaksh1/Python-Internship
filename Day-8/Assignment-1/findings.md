# Day 7 findings

Name: Daksh Amin
Mentor: Ashutosh

## Part 1: Requests and responses

| # | Method | URL | Status code | What came back (one line) |
|---|---|---|---|---|
| 1 | GET | `/products` |200 |All products were displayed. |
| 2 | GET | `/products?category=fashion` |200 |	Fashion products were displayed. |
| 3 | GET | `/products/P103` |200 |	Product P103 details were displayed. |
| 4 | GET | `/products/p103` |404 |Product was not found. |
| 5 | GET | `/products/P999` |404 |Product was not found. |
| 6 | GET | `/price-table/P103?qty=3` |200 |Price details for quantity 3 were displayed. |
| 7 | GET | `/price-table/P103?qty=three` |422 |Invalid quantity value. |
| 8 | POST | `/products/P106` |201 |New product was added. |
| 9 | POST | `/products/P106` (again) |409 |Product already exists. |
| 10 | POST | `/products/P107` |400 |Required product details were missing. |
| 11 | PUT | `/products/P103` (full body) |200 |Product details were updated. |
| 12 | PUT | `/products/P103` (price only) |400 |Request failed because required fields were missing |
| 13 | PATCH | `/products/P101` |200 |Product price was updated. |
| 14 | DELETE | `/products/P106` |200 |Product was deleted. |
| 15 | DELETE | `/products/P106` (again) |404 |Product was not found. |

1. In request 2, is `category=fashion` a path parameter or a query parameter? How can you tell?
It is a query parameter because category=fashion comes after the ? in the URL.
2. Requests 8 and 9 send exactly the same thing. Why are the status codes different?
The first request added the product successfully. The second request failed because the same product ID already existed.
3. Requests 12 and 13 both send only a price. Why does one fail and the other work?
PUT needs all the product details, but PATCH updates only the fields we send. That's why PUT fails and PATCH works.
4. Request 7 gives 422 and request 10 gives 400. Both are client mistakes. What's the difference between them?
422 means the input value has the wrong type. 400 means the request is missing required product details.
5. What changed when you ran request 1 again after request 13?
The price of product P101 changed from 12999 to 13999 after the PATCH request.

## Part 2: Inside a request and a response

1. In the **Curl** box of a POST request, write down the method, the URL, one header and the body.
Method: POST
URL:http://127.0.0.1:8000/products/P108
Header: Content-Type: application/json
Body: Product name, category, price and stock.
2. What is the first line of the `curl -i` output? What are its three parts?
HTTP/1.1 200 OK. It has the HTTP version, status code and status message.
3. What is the `content-type` of the response? What does it tell the client?
The content-type is application/json. It tells us that the response is in JSON format.
4. What status code did `DELETE /products` give, and why?
It gave 405 because DELETE is not allowed on the /products route.
5. Copy one line from the server's log and point out the method, the path and the status code.
Example: GET /products HTTP/1.1 200 OK. GET is the method, /products is the path and 200 is the status code.
6. In the browser's Network tab, what is the **Request Method** and **Status Code** of `/products/P103`?
Request Method: GET
Status Code: 200
7. `/products/P999` and `/productz` are both 404. Who wrote each message, and why are they different?
P999 gives a message from our API because the product was not found. /productz gives a message from FastAPI because the route does not exist.

## Part 3: Exploring FastAPI

1. What does `--reload` do?
It restarts the server automatically when we make changes in the code.
2. What is the difference between `/docs` and `/redoc`?
/docs is used to test APIs. /redoc shows the API documentation in a different format.
3. What is `/openapi.json`, and how is it related to `/docs`?
/openapi.json contains API details. The /docs page uses this information.
4. How does FastAPI decide whether a function parameter is a path parameter or a query parameter?
If the parameter is written in the URL path, it is a path parameter. Otherwise, it is a query parameter.
5. What happens if a query parameter has no default value and the URL doesn't include it? (Try `/search` with no `q` after you build Task 2.)
FastAPI gives a 422 error if a required query parameter is missing.
6. Write one thing you found in the FastAPI documentation that we didn't cover in class.
I learned that FastAPI automatically checks the input data and shows an error if the data is not valid.
