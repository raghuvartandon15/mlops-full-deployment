# Titanic Survival Prediction API with S3 Model Storage

## Overview

This project extends the previous deployment by separating application code and model artifacts.

The FastAPI application is stored inside a Docker image, while the trained model is stored in Amazon S3 and downloaded by AWS Lambda during initialization.

## Architecture

Client (Postman / Application)
↓
API Gateway
↓
AWS Lambda
↓
Docker Image (Amazon ECR)
↓
FastAPI + Mangum + boto3
↓
Amazon S3
↓
Titanic Model (.pkl)

## Tech Stack

* Python
* FastAPI
* Mangum
* boto3
* Docker
* AWS Lambda
* Amazon ECR
* Amazon S3
* API Gateway
* IAM
* Scikit-Learn

## API Endpoints

### GET /home

Returns welcome message from S3-backed deployment.

### POST /predict2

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

1. Train Titanic model.
2. Upload model artifact to Amazon S3.
3. Build Docker image containing API code only.
4. Push image to Amazon ECR.
5. Deploy Lambda using container image.
6. Configure Lambda environment variables.
7. Grant S3 access through IAM role.
8. Download model from S3 during Lambda initialization.
9. Expose endpoint through API Gateway.
10. Test using Postman.

## Key Learnings

* Model artifact storage in Amazon S3
* IAM roles and permissions
* Lambda environment variables
* boto3 integration
* Separation of code and model artifacts
* Production-style ML deployment patterns

## Why This Architecture Is Better

Version 1:
Code + Model → Docker Image

Version 2:
Code → Docker Image
Model → Amazon S3

Benefits:

* Update model without changing application code
* Better model versioning
* Closer to real-world MLOps deployments
* Cleaner deployment workflow
