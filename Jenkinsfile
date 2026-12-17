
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
                echo 'Deploying MailSort with persistent data'

                bat """
                    set "MAILSORT_DATA_DIR=C:/Users/Hruday/OneDrive/Desktop/MailSort/data"
                    set "MAILSORT_CREDENTIALS=C:/Users/Hruday/OneDrive/Desktop/MailSort/credentials.json"
                    set "MAILSORT_TOKEN=C:/Users/Hruday/OneDrive/Desktop/MailSort/token.json"

                    docker compose -p mailsort down
                    if errorlevel 1 exit /b 1

                    docker compose -p mailsort up -d --build
                    if errorlevel 1 exit /b 1
                """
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
