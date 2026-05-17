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
                    pip3 install --quiet flask pytest --break-system-packages
                    python3 -m pytest app/test_app.py -v
                '''
            }
        }

        stage('Build Docker Image') {
            steps {
                sh '''
                    docker build -t devsecops-app:latest .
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
            echo "Pipeline SUCCESS"
        }
        failure {
            echo "Pipeline FAILED"
        }
    }
}
