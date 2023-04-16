FROM python

WORKDIR /app

COPY . .

RUN pip install vk_api
RUN pip install peewee
RUN pip install pymysql
RUN pip install pillow

CMD [ "python", "main.py" ]