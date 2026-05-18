pipeline {
    agent any

    environment {
        IMAGE_NAME    = "avio04/devsecops-app"
        IMAGE_TAG     = "v${BUILD_NUMBER}"
        SONAR_URL     = "http://host.docker.internal:9000"
    }

    stages {

        stage('Checkout') {
            steps { checkout scm }
        }

        stage('Run Tests') {
            steps {
                sh '''
                    pip3 install --quiet flask pytest --break-system-packages
                    python3 -m pytest app/test_app.py -v
                '''
            }
        }

        stage('SonarQube Scan') {
            steps {
                withCredentials([string(credentialsId: 'sonar-token', variable: 'SONAR_TOKEN')]) {
                    sh '''
                        docker run --rm \
                          -v ${WORKSPACE}:/usr/src \
                          sonarsource/sonar-scanner-cli \
                          -Dsonar.projectKey=devsecops-app \
                          -Dsonar.sources=/usr/src/app \
                          -Dsonar.host.url=${SONAR_URL} \
                          -Dsonar.login=${SONAR_TOKEN}
                    '''
                }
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

        stage('Trivy Security Scan') {
            steps {
                sh '''
                    trivy image --exit-code 0 \
                      --severity HIGH,CRITICAL \
                      --no-progress \
                      ${IMAGE_NAME}:${IMAGE_TAG}
                '''
            }
        }

        stage('Push to DockerHub') {
            steps {
                withCredentials([usernamePassword(
                    credentialsId: 'dockerhub-credentials',
                    usernameVariable: 'DOCKER_USER',
                    passwordVariable: 'DOCKER_PASS'
                )]) {
                    sh '''
                        echo $DOCKER_PASS | docker login -u $DOCKER_USER --password-stdin
                        docker push ${IMAGE_NAME}:${IMAGE_TAG}
                        docker push ${IMAGE_NAME}:latest
                    '''
                }
            }
        }
    }

    post {
        success { echo "Pipeline SUCCESS — image pushed to DockerHub" }
        failure { echo "Pipeline FAILED — check logs" }
    }
}
