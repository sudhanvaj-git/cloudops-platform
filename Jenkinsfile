pipeline {
    agent any

    stages {

        stage('Checkout') {
            steps {
                echo 'Checking out CloudOps Platform'
                checkout scm
            }
        }

        stage('Build') {
            steps {
                echo 'Installing Python dependencies'

                sh '''
                    python3 -m venv .venv
                    .venv/bin/pip install -r requirements.txt
                    .venv/bin/pip install -r requirements-dev.txt
                '''
            }
        }

        stage('Automated Testing') {
            steps {
                echo 'Running application tests'

                sh '''
                    mkdir -p reports
                    .venv/bin/python -m pytest \
                    -v --junitxml=reports/pytest-results.xml
                '''
            }
        }
    }

    post {
        always {
            junit allowEmptyResults: true,
                  testResults: 'reports/pytest-results.xml'
        }

        success {
            echo 'CloudOps Platform pipeline completed successfully!'
        }

        failure {
            echo 'CloudOps Platform pipeline failed!'
        }
    }
}
