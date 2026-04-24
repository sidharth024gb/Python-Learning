import requests

class SoupHandler:
    def __init__(self):
        self.__URL = "http://webservices.oorsprong.org/websamples.countryinfo/CountryInfoService.wso"
        self.__AVAILABLE_REQUESTS = [
            "ListOfContinentsByName",
            "ListOfContinentsByCode",
            "ListOfCurrenciesByName",
            "ListOfCurrenciesByCode",
            "ListOfCountryNamesByCode",
            "ListOfCountryNamesByName",
            "ListOfCountryNamesGroupedByContinent",
            "ListOfLanguagesByName",
            "ListOfLanguagesByCode"
        ]
        self.headers = {
            "Content-Type": "text/xml"
        }

    # Format the Body of the SOAP API
    def __build_body(self, req_name): 
        return f"""<?xml version='1.0' encoding='utf-8'?>
        <soap:Envelope xmlns:soap='http://schemas.xmlsoap.org/soap/envelope/'>
            <soap:Body> 
                <{req_name} xmlns="http://www.oorsprong.org/websamples.countryinfo">
                </{req_name}>
            </soap:Body>
        </soap:Envelope>""";

    # Raise a POST request to the API Endpoint
    def post_request(self, req_name):

        if req_name not in self.__AVAILABLE_REQUESTS:
            return f"Error: {req_name} is not a valid request."
        
        try:
            body = self.__build_body(req_name)
            response = requests.post(self.__URL, data=body, headers=self.headers, timeout=10)
            response.raise_for_status()
            
            return response.text
        except requests.exceptions.RequestException as e:
            return f"Network Error: {e}"
    
    # Provide the list of API endpoint functions supported by this handler
    def show_available_requests(self):
        return self.__AVAILABLE_REQUESTS
    
handler = SoupHandler()

print(handler.show_available_requests())
print(handler.post_request("ListOfCurrenciesByName"))
