import RobotsTxt_TheHunterDog.main
USER_AGENT = "GOOGLEBOT"
RobotsTxt_TheHunterDog.main.initRobotsTxt(USER_AGENT, robots_txt_url = "https://www.google.com/robots.txt")
RobotsTxt_TheHunterDog.main.makeRequest("https://www.google.com", USER_AGENT)
