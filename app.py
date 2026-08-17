from flask import Flask
import redis
import os

app = Flask(__name__)
r = redis.Redis(host='redis', port=6379, decode_responses=True)

message = os.environ.get('APP_MESSAGE', 'Сообщение по умолчанию')

@app.route('/')
def home():
    count = r.incr('visits')
    return f'<h1>{message}</h1><p>Страница просмотрена {count} раз(а)</p>'

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
