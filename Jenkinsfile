pipeline {
    agent any

    environment {
        IMAGE_NAME = "devsecops-app"
        IMAGE_TAG  = "v${BUILD_NUMBER}"
    }

    stages {

        stage('Checkout') {
            steps {
                echo 'Pulling code from GitHub...'
                checkout scm
            }
        }

        stage('Run Tests') {
            steps {
                echo 'Running tests inside Docker...'
                sh '''
                    docker run --rm \
                      -v $(pwd):/project \
                      -w /project \
                      python:3.11-slim \
                      sh -c "pip install --quiet flask pytest && cd app && python3 -m pytest test_app.py -v"
                '''
            }
        }

        stage('Build Docker Image') {
            steps {
                echo "Building Docker image: ${IMAGE_NAME}:${IMAGE_TAG}"
                sh '''
                    docker build -t ${IMAGE_NAME}:${IMAGE_TAG} .
                    docker tag ${IMAGE_NAME}:${IMAGE_TAG} ${IMAGE_NAME}:latest
                '''
            }
        }

        stage('Verify Image') {
            steps {
                sh 'docker images | grep devsecops-app'
            }
        }
    }

    post {
        success {
            echo "Pipeline SUCCESS — image ${IMAGE_NAME}:${IMAGE_TAG} is ready"
        }
        failure {
            echo "Pipeline FAILED — check the logs above"
        }
    }
}
