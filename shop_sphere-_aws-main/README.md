# 🛍️ ShopSphere – Online Shopping Website

**ShopSphere** is a simple and user-friendly e-commerce website developed using Python Flask and deployed on Amazon Web Services (AWS). It allows users to browse products, add items to a shopping cart, and complete a demo checkout process.

The project demonstrates how cloud computing services can be used to host and manage a web application.

## 🌐 Live Website

**Project Name:** ShopSphere – Online Shopping Website

**Live URL:** http://3.110.49.164:5000

> Note: The website is hosted on an AWS EC2 instance. The link is accessible only while the EC2 instance and Flask application are running.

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
│
├── templates/
│   ├── index.html
│   ├── cart.html
│   └── success.html
│
├── static/
│   └── css/
│       └── style.css
│
└── venv/
```

## ⚙️ How to Run the Project Locally

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Open the Project Folder

```bash
cd ShopSphere
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate the Virtual Environment

**Windows:**
```bash
venv\Scripts\activate
```

**Linux / macOS:**
```bash
source venv/bin/activate
```

### Step 5: Install Flask

```bash
pip install flask
```

### Step 6: Run the Application

```bash
python app.py
```

### Step 7: Open in Browser

Visit:

```text
http://127.0.0.1:5000
```

## 🚀 Deployment on AWS

The ShopSphere application was deployed using Amazon EC2.

Deployment steps:

1. Created an EC2 instance using Amazon Linux 2023.
2. Configured the required security group rules.
3. Connected to the EC2 instance.
4. Installed Python and configured the Flask environment.
5. Uploaded and configured the project files.
6. Started the Flask application on port 5000.
7. Created an S3 bucket for cloud storage.
8. Created and attached an IAM role to the EC2 instance.
9. Verified EC2 access to the S3 bucket.
10. Configured a CloudWatch CPU utilization alarm.
11. Verified the default VPC networking and Internet Gateway route.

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
