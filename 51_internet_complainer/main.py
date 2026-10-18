from classes import InternetSpeedTwitterBot

object = InternetSpeedTwitterBot()
internet_speed = object.get_internet_speed()
if internet_speed[0] < 250 and internet_speed[1] < 50:
    object.tweet_at_provider()
else:
    print("Your internet is not slow.")
