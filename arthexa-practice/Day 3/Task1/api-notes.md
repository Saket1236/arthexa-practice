# How the Web Works - API Demonstration

## 1. Objective

The objective of this task is to understand how
applications communicate with servers using HTTP
requests, APIs and JSON.

## 2. Request, Response and API

A request is a message sent by a client to a server
to retrieve or submit information.

A response is a message returned by the server after
processing a request.

An API is a set of rules that allows different
software applications to communicate with each other.

## 3. GitHub API

Endpoint: https://api.github.com/users/octocat

Method: GET

Expected Status Code: 200 OK

Information retrieved:

- Login name
- Number of public repositories
- Account creation date

## 4. Invalid GitHub User API

Endpoint: https://api.github.com/users/this-user-should-not-exist-12345

Method: GET

Expected Status Code: 404 Not Found

This status code indicates that the requested
user could not be found on the server.

## 5. Random Dog API

Endpoint: https://dog.ceo/api/breeds/image/random

Method: GET

Expected Status Code: 200 OK

This API returns a random dog image URL.

## 6. Testing Results

| API | Expected Status | Actual Status |
|-----|-----------------|---------------|
| GitHub API | 200 | |
| Invalid GitHub User | 404 | |
| Random Dog API | 200 | |

## 7. Libraries Used

- urllib.request - Sending HTTP requests.
- urllib.error - Handling HTTP errors.
- json - Processing JSON data.

## 8. Conclusion

Through this task, I learned how to send HTTP
requests, retrieve data from public APIs, process
JSON responses and handle API errors using Python.