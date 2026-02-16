from flask import Flask, render_template_string
import os

app = Flask(__name__)

# Generate 50 phones
phones = []
for i in range(1, 51):
    phones.append({
        "name": f"Smartphone {i}",
        "brand": f"Brand {((i - 1) % 5) + 1}",
        "model": f"MDL-{1000 + i}",
        "price": f"₹{15000 + i * 1200}",
        "image": f"https://via.placeholder.com/300x300.png?text=Phone+{i}"
    })

HTML_PAGE = """
<!DOCTYPE html>
<html>
<head>
    <title>Top 50 Latest Smartphones</title>
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/css/bootstrap.min.css" rel="stylesheet">
    <style>
        body {
            background: linear-gradient(to right, #f8f9fa, #e9ecef);
        }
        .card {
            border-radius: 15px;
            transition: 0.3s;
        }
        .card:hover {
            transform: translateY(-8px);
            box-shadow: 0 10px 25px rgba(0,0,0,0.2);
        }
        .price {
            color: #28a745;
            font-weight: bold;
            font-size: 18px;
        }
        .header {
            font-weight: 700;
            color: #343a40;
        }
    </style>
</head>
<body>

<div class="container py-4">
    <h1 class="text-center mb-4 header">📱 Top 50 Latest Smartphones</h1>

    <div class="row">
        {% for phone in phones %}
        <div class="col-lg-3 col-md-4 col-sm-6 mb-4">
            <div class="card p-3 text-center">
                <img src="{{ phone.image }}" class="img-fluid mb-3" alt="phone">
                <h5>{{ phone.name }}</h5>
                <p><strong>Brand:</strong> {{ phone.brand }}</p>
                <p><strong>Model:</strong> {{ phone.model }}</p>
                <p class="price">{{ phone.price }}</p>
                <button class="btn btn-primary w-100">Buy Now</button>
            </div>
        </div>
        {% endfor %}
    </div>
</div>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML_PAGE, phones=phones)

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(debug=True, host="0.0.0.0", port=port)

