FROM python:3.13-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY orders.py test_orders.py ./

CMD ["python", "-c", "from orders import total_sugar; print('sugar:', total_sugar([{'sugar':2},{'sugar':3}]))"]
