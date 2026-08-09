import os
import requests
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

STOCK_NAME = "TSLA"
COMPANY_NAME = "Tesla Inc"
my_email="p6494664@gmail.com"
# my_password = os.getenv("PASSWORD")
my_password = os.getenv("PASSWORD_2")
STOCK_ENDPOINT = "https://www.alphavantage.co/query"
NEWS_ENDPOINT = "https://newsapi.org/v2/everything"
news_api ="4e0e9d87e5c9460a8f547630c9f3a359"
stock_api= "AKNEH8MW1KE874JL"


stock_para={
    "function": "TIME_SERIES_DAILY",
    "symbol": STOCK_NAME,
    "datatype": "json",
    "apikey": stock_api,
}
response = requests.get(STOCK_ENDPOINT, params=stock_para)
response.raise_for_status()
stock_data = response.json()
data = stock_data["Time Series (Daily)"]
data_list = [values for (key, values) in data.items()]
yesterday= data_list[0]
yesteday_closing_value = yesterday["4. close"]

day_before_yesteday= data_list[1]
day_before_yesteday_closing = day_before_yesteday["4. close"]

diffrence = abs(float(yesteday_closing_value)- float(day_before_yesteday_closing))

diff_percent = (diffrence / float(yesteday_closing_value)) * 100



# if diff_percent >= 1:
news_para={
    "apiKey": news_api,
    "qInTitle": COMPANY_NAME,

}
news_response = requests.get(NEWS_ENDPOINT, params= news_para)
articles = news_response.json()["articles"]

three_articles =  articles[:3]

formatted_articles = [f"Headline: {article['title']}.\n\nbrief: {article['description']}" for article in three_articles]
with smtplib.SMTP("smtp.gmail.com") as connection:
    connection.starttls() #make this connection secure
    connection.login(user= my_email, password=my_password)
    for article in formatted_articles:
        # Create email message
        msg = MIMEMultipart()
        msg['From'] = my_email
        msg['To'] = "noobkingdom328@gmail.com"
        msg['Subject'] = "Latest News Update"

        # Attach article content
        msg.attach(MIMEText(article, 'plain', 'utf-8'))

        # Send email
        connection.send_message(msg)




#Optional TODO: Format the message like this: 
"""
TSLA: 🔺2%
Headline: Were Hedge Funds Right About Piling Into Tesla Inc. (TSLA)?. 
Brief: We at Insider Monkey have gone over 821 13F filings that hedge funds and prominent investors are required to file by the SEC The 13F filings show the funds' and investors' portfolio positions as of March 31st, near the height of the coronavirus market crash.
or
"TSLA: 🔻5%
Headline: Were Hedge Funds Right About Piling Into Tesla Inc. (TSLA)?. 
Brief: We at Insider Monkey have gone over 821 13F filings that hedge funds and prominent investors are required to file by the SEC The 13F filings show the funds' and investors' portfolio positions as of March 31st, near the height of the coronavirus market crash.
"""

