
pipeline {
    agent any

    environment {
        IMAGE_NAME = 'nitin21v/devops-flask'
        IMAGE_TAG = 'v2'
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Build Docker Image') {
            steps {
                sh 'docker build -t ${IMAGE_NAME}:${IMAGE_TAG} .'
            }
        }

        stage('Push to Docker Hub') {
            steps {
                script {
                    docker.withRegistry('', 'dockerhub-creds') {
                        docker.image("${IMAGE_NAME}:${IMAGE_TAG}").push()
                    }
                }
            }
        }

        stage('Deploy to EC2') {
            steps {
                sh '''
                    docker pull ${IMAGE_NAME}:${IMAGE_TAG}
                    docker rm -f flask-container || true
                    docker run -d \
                        --name flask-container \
                        --restart unless-stopped \
                        -p 5000:5000 \
                        ${IMAGE_NAME}:${IMAGE_TAG}
                '''
            }
        }
    }
}
