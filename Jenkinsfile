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

        stage('Install Dependencies') {
            steps {
                echo 'Installing Python and dependencies...'
                sh '''
                    apt-get update -qq
                    apt-get install -y -qq python3 python3-pip
                    pip3 install --quiet flask pytest
                '''
            }
        }

        stage('Run Tests') {
            steps {
                echo 'Running pytest...'
                sh '''
                    cd app
                    python3 -m pytest test_app.py -v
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
