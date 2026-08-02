pipeline {
    agent any

    environment {
        AWS_REGION       = "${AWS_REGION}"
        ECR_REPO_URL     = "${ECR_REPO_URL}"
        EKS_CLUSTER_NAME = "${EKS_CLUSTER_NAME}"
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Install & Test') {
            steps {
                sh '''
                    python3 -m venv venv
                    . venv/bin/activate
                    pip install -r requirements.txt pytest
                    pytest
                '''
            }
        }

        stage('Build Docker Image') {
            steps {
                sh "docker build -t $ECR_REPO_URL:$BUILD_NUMBER ."
            }
        }

        stage('Push to ECR') {
            steps {
                sh '''
                    aws ecr get-login-password --region $AWS_REGION | \
                      docker login --username AWS --password-stdin $ECR_REPO_URL
                    docker push $ECR_REPO_URL:$BUILD_NUMBER
                '''
            }
        }

        stage('Deploy to EKS') {
            steps {
                sh '''
                    aws eks update-kubeconfig --region $AWS_REGION --name $EKS_CLUSTER_NAME
                    sed -e "s#IMAGE_URL#$ECR_REPO_URL#g" -e "s#IMAGE_TAG#$BUILD_NUMBER#g" \
                        k8s/deployment.yaml > /tmp/deployment.yaml
                    kubectl apply -f k8s/namespace.yaml -f /tmp/deployment.yaml -f k8s/service.yaml -f k8s/hpa.yaml
                    kubectl rollout status deployment/devops-demo-app -n devops-demo --timeout=180s
                '''
            }
        }
    }

    post {
        success {
            echo "Pipeline succeeded — image $ECR_REPO_URL:$BUILD_NUMBER deployed."
        }
        failure {
            echo "Pipeline failed — check the stage logs above."
        }
    }
}