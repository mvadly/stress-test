from xmlrpc.client import _datetime
from locust import HttpUser, task, between
from util.ip_generator import generate_random_ip

class NoAuthenticatedUser(HttpUser):
    wait_time = between(1, 3)

    @task
    def access_homepage(self):
        ip = generate_random_ip()
        headers = {
            "X-Forwarded-For": ip,
            "Client-IP": ip
        }
        self.client.get("/", headers=headers)
    
    @task
    def post_search_api(self):
        headers = {
            "Accept": "application/json, text/plain, */*",
            "Content-Type": "application/json"
        }
        data = (
            "ixwWcl/57ilFEOXD+wuMDsu1AMc7WmaDIpEFOMRlME/ZIz6Vn5okV364w7ZCZN0RSm6gXvq5TKSQ/"
            "YZDaklGy/OFubKhBDoIM/MW29cAdIeA1GrxQCJUBPP24Ne5kST4E/HGjg+7V23V7jEUFBQCO1hVfrXx6frqbBX+"
            "wbtpasYd3ee5g5vCdTkEWOFtzT21L6+mbCAz43pnDXAgakbhp6/EjLiTQkFPQTOa1qXfW3opRT+3X5X6OVWrWBG98QN7"
        )
        self.client.post("/api/v1/search", headers=headers, data=data)

    @task
    def access_detail_page(self):
        self.client.get("/sale/rumah-cempaka-mas-dast-(testing)-update_1992")


