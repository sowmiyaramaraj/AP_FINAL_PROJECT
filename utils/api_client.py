import requests

class APIClient:

    #get request method to send a GET request to the specified endpoint with optional parameters and headers
    def get(self, endpoint, params=None, headers=None):

        response = requests.get(endpoint, 
                                params = params, 
                                headers=headers)
        return response

    #post request method to send a POST request to the specified endpoint with optional data and headers
    def post(self, endpoint,  json = None, headers=None):
        response = requests.post(endpoint, 
                                 json=json, 
                                 headers=headers)
        return response

    #put request method to send a PUT request to the specified endpoint with optional data and headers
    def put(self, endpoint, json = None, headers=None):
        response = requests.put(endpoint, 
                                json=json, 
                                headers=headers)
        return response

    #delete request method to send a DELETE request to the specified endpoint with optional headers
    def delete(self, endpoint, headers=None):
        response = requests.delete(endpoint, headers=headers)
        return response