# Kubernetes Expense Tracker

A cloud-based Expense Tracker web application developed using Python Flask, MongoDB, Docker, and Kubernetes. This project demonstrates how to containerize a web application and deploy it using Kubernetes with multiple application replicas and persistent database storage.

## Project Overview

The Kubernetes Expense Tracker allows users to manage their daily income and expenses through a simple web interface. Users can add transactions, view their transaction history, track total income and expenses, and calculate their remaining balance.

The application is containerized using Docker and deployed on a Kubernetes cluster using Minikube.

### Architecture Workflow

1. User accesses the Expense Tracker through a web browser.
2. Kubernetes NodePort Service receives the incoming request.
3. The request is forwarded to the Flask application running inside Kubernetes Pods.
4. Flask processes the user's request.
5. The application communicates with MongoDB through the MongoDB Kubernetes Service.
6. MongoDB stores transaction information in persistent storage.
7. The updated information is displayed on the web application.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web application framework |
| HTML | Frontend structure |
| CSS | Frontend styling |
| MongoDB | Database |
| Docker | Application containerization |
| Kubernetes | Container orchestration |
| Minikube | Local Kubernetes cluster |
| Ubuntu EC2 | Hosting environment |

## Project Features

- Add income transactions.
- Add expense transactions.
- View transaction history.
- Delete transactions.
- Calculate total income.
- Calculate total expenses.
- Display current balance.
- Persistent MongoDB database storage.
- Kubernetes deployment with 3 application replicas.
- Containerized application using Docker.

## Project Structure

```text
kubernetes-expense-tracker/
│
├── Main Application Files/
│   ├── app.py
│   ├── Dockerfile
│   └── requirements.txt
│
├── Application Folder/
│   ├── Templates/
│   │   └── index.html
│   └── Static/
│       └── style.css
│
├── KUBERNETES/
│   ├── deployment.yaml
│   ├── mongodb.yaml
│   └── service.yaml
│
├── KUBE-EXPENSE-TRACKER-SCREENSHOTS/
│   ├── DOCKER IMG.png
│   ├── GET SVC.png
│   ├── KUBE-EC2.png
│   ├── KUBE-GET-ALL.png
│   ├── KUBE-PORT-FORWARDING.png
│   ├── KUBE-PROJECT-OUTPUT.png
│   ├── KUBE-SG.png
│   └── PODS&DEPLOYMENT.png
│
└── Kubernetes Expense Tracker Architecture.png
```

## Deployment Steps

### 1. Build Docker Image

```bash
docker build -t expense-tracker:v1 .
```

### 2. Load Image into Minikube

```bash
minikube image load expense-tracker:v1
```

### 3. Deploy MongoDB

```bash
kubectl apply -f KUBERNETES/mongodb.yaml
```

### 4. Deploy Expense Tracker

```bash
kubectl apply -f KUBERNETES/deployment.yaml
```

### 5. Create Kubernetes Service

```bash
kubectl apply -f KUBERNETES/service.yaml
```

### 6. Verify Kubernetes Resources

```bash
kubectl get pods
kubectl get deployments
kubectl get services
kubectl get pvc
```

### 7. Access the Application

The application is exposed using a Kubernetes NodePort Service.

```text
http://<EC2-PUBLIC-IP>:30080
```

Make sure TCP port 30080 is allowed in the EC2 Security Group.

## Learning Outcomes

Through this project, I gained practical experience in:

- Developing a web application using Python Flask.
- Working with MongoDB for database management.
- Creating Docker images and containers.
- Deploying containerized applications using Kubernetes.
- Configuring Kubernetes Pods, Deployments, and Services.
- Implementing persistent storage for MongoDB.
- Hosting and accessing applications through AWS EC2.

## Conclusion

The Kubernetes Expense Tracker project demonstrates the deployment of a containerized web application using Docker and Kubernetes. It provides practical experience in container orchestration, database integration, application deployment, and cloud infrastructure management.

## Author

**Rudra S Dev**
