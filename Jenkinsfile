pipeline {
    agent any

    environment {
        IMAGE_NAME = "devsecops-app"
        IMAGE_TAG  = "v${BUILD_NUMBER}"
    }

    stages {

        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Run Tests') {
            steps {
                sh '''
                    docker run --rm \
                      -v ${WORKSPACE}:/project \
                      python:3.11-slim \
                      sh /project/run_tests.sh
                '''
            }
        }

        stage('Build Docker Image') {
            steps {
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
