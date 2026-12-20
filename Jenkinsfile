pipeline {
    agent any

    stages {

        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Install Dependencies') {
            steps {
                sh '''
                    python3 -m pip install -r requirements.txt
                '''
            }
        }

        stage('Run Tests') {
            steps {
                sh 'python3 -m pytest'
            }
        }

        stage('Docker Build') {
            steps {
                sh '''
                    docker build -t cloudops-platform:day14 .
                '''
            }
        }

        stage('Verify Docker Image') {
            steps {
                sh '''
                    docker images cloudops-platform
                '''
            }
        }
    }
}
