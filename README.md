# 🛍️ ShopSphere – Online Shopping Website

**ShopSphere** is a demo e-commerce website built with Python Flask. Users can browse products, add items to a session-based shopping cart, and complete a demo checkout. Checkout does not process payments or persist orders.

The project demonstrates how cloud computing services can be used to host and manage a web application.

## 🌐 Live Website

**Project Name:** ShopSphere – Online Shopping Website

The previous EC2 URL, `http://3.110.49.164:5000`, is currently unavailable. Follow the deployment steps below and replace it with the instance's current public IP after the service is running.

## ✨ Features

- Attractive and user-friendly shopping interface.
- Product listing with product details.
- Add to Cart functionality.
- Shopping cart to view selected products.
- Checkout functionality.
- Order success confirmation page.
- Session-based cart management.
- Responsive styling using CSS.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web application framework |
| HTML5 | Website structure |
| CSS3 | Website styling |
| AWS EC2 | Website hosting |
| AWS S3 | Cloud object storage |
| AWS IAM | Access and permissions management |
| AWS CloudWatch | Resource monitoring and alarms |
| Amazon VPC | Network infrastructure |

## ☁️ AWS Services Used

### 1. Amazon EC2
Used to launch and host the ShopSphere web application on an Amazon Linux 2023 instance.

### 2. Amazon S3
Used to create a cloud storage bucket named `shopsphere-products-2026-rashee` for storing project files.

### 3. AWS IAM
An IAM role named `ShopSphere-EC2-S3-Role` was attached to the EC2 instance to provide permission to access S3.

### 4. Amazon CloudWatch
Used to monitor EC2 CPU utilization through a CloudWatch alarm named `ShopSphere-High-CPU-Alarm`.

### 5. Amazon VPC
Used the default VPC with configured subnets, route table, and Internet Gateway to provide network connectivity.

## 📁 Project Structure

```text
ShopSphere/
│
├── app.py
├── requirements.txt
├── deploy/
│   └── shopsphere.service
├── templates/
│   ├── index.html
│   ├── cart.html
│   └── success.html
├── static/
│   └── css/
│       └── style.css
└── tests/
    └── test_app.py
```

## ⚙️ How to Run the Project Locally

### Step 1: Clone the Repository

```bash
git clone https://github.com/palakpathak83/shop_sphere.git
```

### Step 2: Open the Project Folder

```bash
cd shop_sphere
```

### Step 3: Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 4: Activate the Virtual Environment

**Windows:**
```bash
.venv\Scripts\activate
```

**Linux / macOS:**
```bash
source .venv/bin/activate
```

### Step 5: Install Flask

```bash
pip install -r requirements.txt
```

### Step 6: Run the Application

```bash
python app.py
```

The app listens on `0.0.0.0:5000`. Set a session secret before starting it:

**Windows PowerShell:**
```powershell
$env:SECRET_KEY = (python -c "import secrets; print(secrets.token_hex(32))")
```

**Linux / macOS:**
```bash
export SECRET_KEY="$(python3 -c 'import secrets; print(secrets.token_hex(32))')"
```

Run the tests with `python -m unittest discover -s tests`.

### Step 7: Open in Browser

Visit:

```text
http://127.0.0.1:5000
```

## 🚀 Deployment on AWS

The previously published EC2 instance is not currently reachable. To deploy this version on an Amazon Linux EC2 instance:

1. Install Git, Python 3, and pip on the instance, then clone this repository to `/home/ec2-user/shop_sphere`.
2. From the repository directory, create an environment and install dependencies:

   ```bash
   python3 -m venv .venv
   .venv/bin/pip install -r requirements.txt
   ```

3. Create a persistent session secret in a root-readable environment file:

   ```bash
   sudo sh -c 'printf "SECRET_KEY=%s\n" "$(openssl rand -hex 32)" > /etc/shopsphere.env'
   sudo chmod 600 /etc/shopsphere.env
   ```

4. Install and start the systemd service:

   ```bash
   sudo cp deploy/shopsphere.service /etc/systemd/system/shopsphere.service
   sudo systemctl daemon-reload
   sudo systemctl enable --now shopsphere
   sudo systemctl status shopsphere
   ```

5. Allow inbound TCP port `5000` in the EC2 security group, then check `http://<EC2-public-IP>:5000/healthz`. The application is a demo and does not process payments. Use HTTPS through a reverse proxy before handling real customer data.

## 📌 Future Improvements

- Integration with Amazon RDS for database management.
- Integration of S3-hosted product images into the website.
- User registration and login system.
- Online payment gateway integration.
- Product search and category filters.
- Improved security and production-ready deployment.
- Load balancing and auto scaling for better scalability.

## 🎯 Project Objective

The main objective of this project is to understand the practical implementation of cloud computing by deploying an e-commerce web application using Amazon Web Services.

It demonstrates cloud hosting, storage, access management, monitoring, and networking through a practical project.

## 👩‍💻 Author

**Developed as a Cloud Computing Project**

**Project Title:** Scalable E-Commerce Website Using Amazon Web Services

---

⭐ If you find this project useful, feel free to explore the repository!
