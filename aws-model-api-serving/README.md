# Titanic Survival Prediction API on AWS Lambda

## Overview

This project deploys a Titanic Survival Prediction Machine Learning model as a serverless API using AWS Lambda and API Gateway.

The trained Scikit-Learn model is packaged directly inside a Docker container image and deployed through Amazon ECR.

## Architecture

Client (Postman / Application)
↓
API Gateway
↓
AWS Lambda
↓
Docker Image (Amazon ECR)
↓
FastAPI + Mangum
↓
Titanic Survival Model (.pkl)

## Tech Stack

* Python
* FastAPI
* Mangum
* Docker
* AWS Lambda
* Amazon ECR
* API Gateway
* Scikit-Learn

## API Endpoints

### GET /

Returns a welcome message.

Response:

{
"message": "welcome to the app"
}

### POST /predict

Request:

{
"pclass": 1,
"sex": "female",
"age": 20,
"familysize": 2,
"fare": 1000
}

Response:

{
"prediction": 1,
"result": "congrats you survived"
}

## Deployment Workflow

1. Train Titanic Survival model.
2. Save model as ml_pipiline.pkl.
3. Package model and API inside Docker image.
4. Push image to Amazon ECR.
5. Deploy Lambda using ECR image.
6. Create API Gateway routes.
7. Test endpoint using Postman.

## Key Learnings

* Dockerizing ML applications
* AWS Lambda container deployments
* Amazon ECR
* FastAPI + Mangum integration
* API Gateway routing
* CloudWatch debugging
* Serverless inference APIs
