pipeline {
    agent any

    environment {
        ENV_FILE = '.env'
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Backend Unit Tests') {
            agent { docker { image 'python:3.11-slim' } }
            steps {
                sh '''
                  cd backend
                  python -m pip install --upgrade pip
                  pip install -r requirements.txt
                  pip install pytest
                  pytest -q
                '''
            }
        }

        stage('Docker Build') {
            steps {
                withEnv(["$(cat ${ENV_FILE} | xargs)"]) {
                    sh '''
                      docker build --build-arg APP_ENV=$APP_ENV \
                                   --build-arg SECRET_KEY=$SECRET_KEY \
                                   -t safesight-backend ./backend
                      docker build -t safesight-frontend ./frontend
                    '''
                }
            }
        }
    }
}
