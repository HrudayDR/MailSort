
pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                echo 'Getting MailSort source code from GitHub'
                checkout scm
            }
        }

        stage('Install Dependencies') {
            steps {
                echo 'Installing MailSort dependencies'
                bat 'python -m pip install -r requirements.txt'
                bat 'python -m pip install pytest'
            }
        }

        stage('Test') {
            steps {
                echo 'Running MailSort automated tests'
                bat 'python -m pytest -v'
            }
        }

        stage('Build Docker Images') {
            steps {
                echo 'Building MailSort Docker images'
                bat 'docker compose build'
            }
        }

        stage('Deploy') {
            steps {
                echo 'Deploying MailSort'
                bat 'docker compose down'
                bat 'docker compose up -d --build'
            }
        }
    }

    post {
        success {
            echo 'MailSort CI/CD pipeline completed successfully!'
        }
        failure {
            echo 'MailSort pipeline failed. Check the build logs.'
        }
    }
}
